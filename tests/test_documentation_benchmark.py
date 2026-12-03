"""Independent edge checks for the synthetic study; no model is being evaluated."""
import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from lib.documentation_contracts import (classify_drift, evidence, pack_records,
                                        render_record, wrap_blocks)
from documentation_benchmark import score_blocks


def small_record(rid='DEMO-A'):
    return {'id':rid, 'domain':'support', 'title':'Access limit', 'owner':'Demo owner',
            'status':'approved','effective_from':'2026-11-01',
            'source':{'id':'SYN-'+rid,'revision':'2'},
            'context':{'purpose':'Investigate an incident.',
                       'rationale':'Short access reduces the time a diagnostic role stays active.',
                       'example':'An approved session ends at 12:00 UTC.'},
            'facts':[{'id':rid+'.rule','kind':'condition','text':'Access is allowed only while elapsed_hours < 2.','critical':True},
                     {'id':rid+'.exception','kind':'exception','text':'Do not allow writes, even for approved support access.','critical':True}]}


def comparable():
    policy={'id':'DEMO','schema_version':'1.0','revision':'2','status':'approved',
            'effective_from':'2026-11-01','max_evidence_age_days':30,'scope':{'workspace':'fictional'},
            'fields':{'operator':'<','value':2,'unit':'hours','exceptions':['revoked']}}
    snapshot={'coverage':'complete','schema_version':'1.0','policy_revision':'2','observed_at':'2026-12-01',
              'scope':{'workspace':'fictional'},'fields':copy.deepcopy(policy['fields'])}
    return policy,snapshot


class EvidenceChecks(unittest.TestCase):
    def test_scope_negation_and_boundary_survive_all_projections(self):
        record=small_record()
        for mode in ('full_markdown','concise_markdown','core_markdown','compact_core','task_bundle'):
            score=score_blocks([(record['id'],render_record(record,mode))],mode,
                               ['DEMO-A.rule','DEMO-A.exception','DEMO-A.source'],{'DEMO-A':record})
            self.assertTrue(score['complete'],mode)

    def test_fact_id_without_complete_text_earns_no_credit(self):
        r=small_record()
        score=score_blocks([('DEMO-A','DEMO-A.exception Do not allow writes')],'full_markdown',
                           ['DEMO-A.exception'],{'DEMO-A':r})
        self.assertEqual(score['retained'],0)

    def test_same_status_in_wrong_record_earns_no_credit(self):
        a,b=small_record('DEMO-A'),small_record('DEMO-B')
        score=score_blocks([('DEMO-B',render_record(b))],'full_markdown',
                           ['DEMO-A.status'],{'DEMO-A':a,'DEMO-B':b})
        self.assertEqual(score['retained'],0)

    def test_json_escaping_and_unicode_do_not_lose_evidence(self):
        r=small_record()
        r['facts'][0]['text']='Use the label "München"; do not change it to "Munchen".'
        for mode in ('compact_core','task_bundle'):
            score=score_blocks([('DEMO-A',render_record(r,mode))],mode,['DEMO-A.rule'],{'DEMO-A':r})
            self.assertTrue(score['complete'])

    def test_compact_record_identity_must_match_its_container(self):
        r=small_record(); payload=json.loads(render_record(r,'compact_core'));payload['record']='DEMO-B'
        score=score_blocks([('DEMO-A',json.dumps(payload))],'compact_core',['DEMO-A.rule'],{'DEMO-A':r})
        self.assertEqual(score['retained'],0)
        self.assertEqual(score['invalid_block_ids'],['DEMO-A'])

    def test_core_markdown_and_json_keep_identical_evidence(self):
        r=small_record();required=list(evidence(r))
        markdown=score_blocks([('DEMO-A',render_record(r,'core_markdown'))],'core_markdown',required,{'DEMO-A':r})
        compact=score_blocks([('DEMO-A',render_record(r,'compact_core'))],'compact_core',required,{'DEMO-A':r})
        self.assertEqual(markdown['missing_fact_ids'],compact['missing_fact_ids'])

    def test_core_loses_rationale_but_explanation_profile_retains_it(self):
        r=small_record()
        core=score_blocks([('DEMO-A',render_record(r,'compact_core','explanation'))],
                          'compact_core',['DEMO-A.rationale'],{'DEMO-A':r})
        explanation=score_blocks([('DEMO-A',render_record(r,'task_bundle','explanation'))],
                                 'task_bundle',['DEMO-A.rationale'],{'DEMO-A':r})
        self.assertFalse(core['complete'])
        self.assertTrue(explanation['complete'])

    def test_atomic_packing_does_not_clip_an_exception_to_fit(self):
        r=small_record()
        count=lambda s:len(s.encode('utf-8'))
        needed=count(wrap_blocks([('DEMO-A',render_record(r,'compact_core'))]))
        self.assertEqual(pack_records(['DEMO-A'],{'DEMO-A':r},'compact_core','decision',count,needed-1),[])
        self.assertEqual(len(pack_records(['DEMO-A'],{'DEMO-A':r},'compact_core','decision',count,needed)),1)

    def test_corpus_gold_ids_resolve_without_duplicate_facts(self):
        data=json.loads((ROOT/'datasets/documentation-contracts/corpus.json').read_text())
        tasks=json.loads((ROOT/'datasets/documentation-contracts/tasks.json').read_text())['tasks']
        allfacts={}
        for record in data['records']:
            for fid,text in evidence(record).items():
                self.assertNotIn(fid,allfacts)
                allfacts[fid]=text
        for task in tasks:
            for fid in task['required_fact_ids']:
                self.assertIn(fid,allfacts,task['id'])


class DriftChecks(unittest.TestCase):
    def test_clean_evidence_is_only_structurally_aligned(self):
        p,s=comparable()
        result=classify_drift(p,s,'2026-12-03')
        self.assertEqual(result['status'],'ALIGNED')
        self.assertEqual(result['reason'],'mapped_fields_equal')
        self.assertNotIn('runtime_verified',result)

    def test_exclusive_to_inclusive_boundary_is_a_difference(self):
        p,s=comparable();s['fields']['operator']='<='
        self.assertEqual(classify_drift(p,s,'2026-12-03')['differences'],['operator'])

    def test_missing_evidence_is_not_alignment(self):
        p,_=comparable()
        self.assertEqual(classify_drift(p,None,'2026-12-03')['status'],'UNVERIFIED')

    def test_conflicting_evidence_never_picks_the_first(self):
        p,s=comparable();other=copy.deepcopy(s);other['fields']['value']=3
        self.assertEqual(classify_drift(p,[s,other],'2026-12-03')['status'],'CONFLICT')
        self.assertEqual(classify_drift(p,[other,s],'2026-12-03')['status'],'CONFLICT')

    def test_prose_only_change_requires_review(self):
        p,s=comparable()
        self.assertEqual(classify_drift(p,s,'2026-12-03',True)['status'],'UNVERIFIED')

    def test_different_scope_never_proves_alignment(self):
        p,s=comparable();s['scope']['workspace']='different'
        self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'NOT_COMPARABLE')

    def test_deleted_mapped_field_is_not_equal_to_present_field(self):
        p,s=comparable();del s['fields']['exceptions']
        self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'DIVERGED')

    def test_future_snapshot_is_not_current_evidence(self):
        p,s=comparable();s['observed_at']='2027-01-01'
        self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')

    def test_missing_policy_metadata_fails_closed(self):
        for key in ('scope','schema_version','revision','effective_from','fields','max_evidence_age_days'):
            p,s=comparable();del p[key]
            self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED',key)

    def test_unknown_matching_schemas_are_not_supported(self):
        p,s=comparable();p['schema_version']=s['schema_version']='99.0'
        self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')

    def test_invalid_observation_date_is_not_aligned(self):
        p,s=comparable();s['observed_at']='2026-11-99'
        self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')

    def test_empty_snapshot_list_means_missing_evidence(self):
        p,s=comparable()
        self.assertEqual(classify_drift(p,[],'2026-12-03')['reason'],'missing_evidence')

    def test_stale_or_partial_evidence_is_not_alignment(self):
        p,s=comparable()
        self.assertEqual(classify_drift(p,s,'2027-01-15')['reason'],'evidence_exceeds_freshness_window')
        s['coverage']='partial'
        self.assertEqual(classify_drift(p,s,'2026-12-03')['reason'],'incomplete_snapshot_coverage')

    def test_boolean_is_not_a_valid_numeric_value(self):
        p,s=comparable();p['fields']['value']=1;s['fields']['value']=True
        self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')

    def test_empty_scope_leaves_and_nonfinite_numbers_fail_closed(self):
        for blank in (None,''):
            p,s=comparable();p['scope']['workspace']=s['scope']['workspace']=blank
            self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')
        for invalid in (None,float('nan'),float('inf')):
            p,s=comparable();p['fields']['value']=s['fields']['value']=invalid
            self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')

    def test_missing_unit_or_null_exception_is_not_alignment(self):
        for key,bad in (('unit',None),('exceptions',None),('operator','approximately')):
            p,s=comparable();p['fields'][key]=s['fields'][key]=bad
            self.assertEqual(classify_drift(p,s,'2026-12-03')['status'],'UNVERIFIED')


if __name__=='__main__':
    unittest.main()
