---
layout: default
title: "When Can You Reuse an AI Answer?"
description: "Test when a saved assistant answer can be reused across policy scope, revisions and time, and when it must be fetched again."
permalink: /labs/ai-ready/engineering/when-to-reuse-an-ai-answer/
status: reviewed
verified: true
robots: index,follow
sitemap: true
last_reviewed: 2026-12-17
last_modified_at: 2026-12-26
review_method: "Editorial review, RFC 9111 and RedisVL references, eight retained and 36 additional executed local checks. No model or live service ran."
evidence_review_mode: selective_or_heuristic
primary_topic: ai-architecture
search_intent: "decide when to reuse a cached AI answer after a policy change"
career_impact: mapped
career_skills: [ai-agents-mcp, ai-evaluation]
hide_global_cta: true
tags: [ai, engineering, caching, business-rules]
# ai-discovery-managed:start
structured_data:
  type: TechArticle
primary_topic: "ai-architecture"
ai_sidecar: "/ai/pages/labs--ai-ready--engineering--when-to-reuse-an-ai-answer.json"
semantic_links:
  - type: "parent_context"
    title: "AI engineering and architecture"
    url: "/labs/ai-ready/"
  - type: "same_domain"
    title: "AI Engineering for Consultants and Systems Analysts"
    url: "/labs/ai-ready/engineering-course/"
  - type: "same_domain"
    title: "AI Engineering 04–06 · Does the receiving desk need an agent?"
    url: "/labs/ai-ready/engineering-course/connected-systems/"
  - type: "same_domain"
    title: "AI Engineering 01–03 · What can the assistant prove?"
    url: "/labs/ai-ready/engineering-course/foundations/"
  - type: "same_domain"
    title: "AI Engineering 10–12 · Would you approve the pilot?"
    url: "/labs/ai-ready/engineering-course/production/"
  - type: "same_domain"
    title: "AI Engineering 07–09 · The scanner lost its reply. What now?"
    url: "/labs/ai-ready/engineering-course/reliable-systems/"
# ai-discovery-managed:end
---
# When Can You Reuse an AI Answer?

**Reuse a result only when the conditions that made it correct still apply.** A familiar question is not enough. A cache is a place where we keep the result of earlier work, so that we do not have to do the same work again. The difficult part is deciding what counts as the same work.

Consider a shop that offers online orders for collection. A customer asks how long the shop will hold a parcel. The answer comes back almost immediately: three days. It is a popular question, and the assistant has saved the reply from earlier that morning. Another customer asks the same thing, but wants to collect an order in another country. The assistant answers in the same way. This time the correct answer is five days.

The first answer was right. The second answer was wrong. Yet the model did not make a new mistake in the second exchange. In fact, it may never have been called. The application took a result that was correct in one situation and used it in a different one. If a team looks only at response time and model cost, this could appear to be a successful optimisation.

I like this example because it puts the question of correctness before the question of performance. Before choosing a cache, we need to understand the information we intend to reuse, who owns it, and why it might change. In this lesson, the shop's policies are examples, not statements about actual national legislation or a particular retailer.

## Three places to save work

Follow one request through a typical assistant. The application receives the question. It identifies the type of request and the market that applies. A retrieval service reads the relevant policy from an approved source. A large language model, or LLM, can then use that policy to prepare a reply. The application checks the result and delivers it to the customer.

There are several places where we could avoid repeating work. The first is the model input. A model may receive the same instructions, examples and tool descriptions thousands of times. Some inference systems can reuse computations for a matching input prefix. A prefix is the beginning of a sequence. In this case, processing that common part again may be unnecessary, but the system still generates a new answer for the current request. This is usually called prompt caching. It is not the same as retrieving a previous reply.

The second place is the information supplied to the model. A service may read the same approved policy repeatedly. Instead of opening and processing the document each time, we can keep a verified extract, together with its source and version. We still need to establish that the extract applies to the current situation. If the extract is just a number of days, ordinary application code can often turn it into the final message without a model. The model might still be useful for recognising a question asked in everyday language.

The third place is the finished answer. That is what the collection assistant in our opening example reused. It can save the entire cost of generating that answer again, but the saved reply contains the assumptions that were true at the time of generation. If the market, language, instructions or policy change, we may have to produce a different answer. A personalised reply carries even more conditions. For the first implementation, I would restrict shared answer reuse to a small set of public, stable facts and leave personalised questions outside it.

This gives us three very different decisions. We can reuse model computation, reuse verified evidence, or reuse the final wording. They have different benefits and different risks. When someone says that they want to introduce caching into an AI application, I would ask which of these three they mean. Otherwise we might spend time designing a solution to the wrong bottleneck.

## What actually makes two requests equivalent?

Return to the collection desk. A customer asks, "How long do I have to collect my order?" Another asks, "For how many days will the parcel stay in the shop?" A language model or an intent classifier could recognise that these questions concern the same collection window. That still tells us very little about whether the same answer applies.

The market is one important condition. The fulfilment method is another. A parcel waiting in a shop may follow a different rule from a parcel waiting in a pickup locker. We also need to distinguish the general policy from the status of a particular order. A customer asking, "Can I collect my parcel tomorrow?" may need a live order check, including whether it has arrived and when its individual deadline expires. That is not equivalent to asking about the general collection period.

An exact cache uses a key. Think of the key as the address of a drawer. If we know the topic, the market and the type of collection, we can find the drawer containing the corresponding policy. If we save final sentences, we must also consider the language and the version of the rules used to form those sentences. With a structured fact, we can keep the number and its source in the drawer, then render it in the requested language after retrieval. We do not need a separate copy of the same fact merely because the user asks in Polish or English.

A semantic cache adds another kind of lookup. It represents the meaning of a question as a vector, a set of numbers used for similarity search. This is useful when people express the same intent in different ways. The vector search offers a possible match among existing entries. But similarity is not equivalence. A question about a shop and a question about a locker may be close in that mathematical space. The two policies can still differ. Filtering candidates by the correct market, collection method and source revision is essential; a similarity score on its own cannot establish those facts.

A practical design is to identify the intended operation first. If the request has an ambiguous location or collection method, ask for that detail rather than guessing it from a familiar question. Get the actual scope from an appropriate source, such as an explicit and validated selection in the application. Do not treat an LLM's confident interpretation as an authorised lookup for a person's order. A public-policy route can accept a verified scope. An order-specific request goes to a separate service that checks identity and access before reading the order.

## A timer is not a policy change detector

Now let us add time. At nine in the morning the Polish shop has a three-day policy. We load that rule, check it and save the result for sixty seconds. Fifty-nine seconds later, a customer asks the same question. Is it safe to reuse the result?

We have not supplied enough information to answer. If the three-day rule remains in force, the result may still be usable. If a different policy took effect thirty seconds after the hour, the saved result is already out of date. It does not matter that there is one second left on the timer.

A time to live, or TTL, is a limit on how long we allow an entry to be reused without loading it again. It is not proof that the world stays unchanged during that period. To know whether a business rule is current, we need to know the effective revision. That means the version which is actually in force for the requested scope, at the time of the decision. The latest published document is not necessarily that version. A shop can publish the January policy in December.

Instead of maintaining a collection of old answers and hoping the timer will protect us, the application can ask an authoritative policy directory which revision applies. On receipt of a new revision, the address of the drawer changes. The result saved under the earlier revision stops being eligible for the new request. No one needs to scan every question in the cache and decide whether it refers to the updated policy. We can remove old entries later for resource management.

There is also a small but important race. The application reads the active revision, then starts loading its content. During that work another revision becomes effective. We should not save and present the newly loaded old rule as if it were still current. A second check can detect this change and reject the result. A real implementation needs a documented consistency guarantee from the policy service and a point at which the answer is considered valid. A second read in a program is not a promise that the rule cannot change a moment later. If the business requires an atomic decision and write, that must happen inside the system that owns them. A speech assistant cannot make such a guarantee from a cached reply.

What if the policy directory is unreachable? For this particular collection-window assistant, the design is deliberately conservative. We cannot establish which rule is current, so we do not present a cached answer as current. We can explain that verification is unavailable. Some less critical applications can define an explicit allowance for older information. The business should own that allowance and the user should be told what is old. That is a different contract, not an automatic consequence of using a cache.

<figure>
  <img src="/assets/img/learning/ai-engineering/public-policy-reuse.svg" width="480" height="420" loading="lazy" decoding="async" alt="Select a public policy and effective revision; reuse only a matching verified fact within its lifetime, recheck the revision, then format the answer. Unknown or changed revision yields no verified answer. Personal orders take a separate route.">
  <figcaption>The app reuses verified facts, not permissions or authority to make a new business commitment.</figcaption>
</figure>

## Build the smallest system that can keep the promise

I would start with a policy service returning the effective revision and a structured public rule. The cache stores only verified facts for a known scope and revision. The application checks those facts, runs any necessary business rule and formats the response. If the question is not supported by the public guide, it takes the fresh, appropriate route rather than attempting a cache hit.

Here the LLM can help interpret language; it does not determine which policy is in force. A conventional program performs the lookup, checks identity and validity, and fills the message. There is no reason to introduce an agent loop just to turn a verified number into a sentence. If an agent uses the same service as a tool, its runtime still needs to apply the same rules. A tool schema can say what fields a caller needs to supply. It cannot establish by itself that the caller is permitted to see the requested data.

For a small Python service, a dictionary with a structured key may be enough while we explore the logic. A shared cache such as Redis can be useful when multiple application instances process the same public lookups. If the queries actually require flexible matching, a vector index such as the one used by RedisVL's semantic cache can help search existing entries. I would not add it until a simple key is unable to handle an important class of requests. We also need to evaluate the additional retrieval cost, invalidation behaviour and error cases that a new component introduces.

A shared cache is not necessarily appropriate for every class of data. For example, a response about an individual SAP business partner, payment terms or a blocked sales order may contain confidential information. Even if the person was authorised when the answer was created, their access could later be withdrawn. The public rule cache in our example must never store a personal order answer. A private-data design requires a separate assessment of permissions, revalidation, retention, deletion and isolation. Merely adding a user identifier to a cache key does not solve the problem of access withdrawal.

## How would we know whether caching helped?

Start with the fresh path as a reference. If a fixed rule and a cheap database query already provide an answer quickly enough, the cache may add more operational work than value. Measure the parts of the request that consume time and resources before adding another service. This is where the tracing approach from the observability lesson helps. We can distinguish time waiting for the policy service, time spent generating a response and time spent validating the result.

Then test a set of ordinary requests and a set of changes. Repeat the shop question before expiry. Change the market. Change the type of collection. Make a future policy effective while the old entry is still fresh. Make the revision directory fail. Ask a similar question about a particular order. Each case should have an expected answer or an expected decision not to answer. A fast response with the wrong collection window is a failure, not a successful cache hit.

There are two measures I find useful together: how many requests avoided expensive work, and how many reused results remained correct under a reference check. For example, in a prepared set of one hundred requests, an exact cache might find forty possible hits. If two would have used an inapplicable rule, it would be misleading to celebrate forty successful reuses. The figures are illustrative, not measurements of a running service. In a pilot, compare the candidate with the fresh path under the same known business conditions. Record the time, costs, verified hits and wrong reuses separately. Do not run shadow queries containing private data unless that processing is permitted.

We should be especially suspicious of a performance improvement that comes from not consulting an authority any longer. If the revision check costs as much as loading a two-field policy, caching the finished answer may not be worth the effort. On the other hand, a version check can be relatively cheap when producing the result involves reading and analysing a long document. The architecture should follow those observed costs and the value of accuracy, rather than a desire to use the newest cache technology.

Here is a useful mental test. Before you let a saved answer go back to the customer, ask: what could make it wrong now? If you can name those conditions and verify them, you can design a meaningful reuse boundary. If the only evidence is that the words sounded similar or the timer has not expired, you know much less than you think.

## After listening: change the rule before the clock runs out

**Problem.** A fast saved answer can continue to give yesterday's answer after a policy revision, even though its timer hasn't expired.

**Operating context.** This exercise reuses answers about public collection policies only. Use Python 3.10 or newer; no packages or credentials are needed. The caller supplies a revision it has independently established is current. The key combines topic, market and revision; the timer limits reuse even within the same key.

**Worked example.** At second 59, a repeat of the original request reuses the saved reply. At that same second the same question for another market reads a different record. When the current revision changes, the next request reads the new rule before the original timer expires. A separate run checks expiry at exactly sixty seconds. Another makes the source unavailable after the newer answer expires. The system can no longer verify it. And if the policy changes but the new text can't be loaded yet, even an unexpired answer from the old revision stays out of the reply.

Download [the Python exercise](/assets/examples/ai-policy-cache/policy_cache.py). Run `python3 policy_cache.py` and predict which cases should load, reuse or remain unverified. Then remove the policy revision from the lookup key, leaving the freshness check in place. Run the exercise again. The new-revision case should fail because the timer allows the older reply. Restore the key and explain why checking the revision is a separate step from reading the new rule. Keep that separate from caching the model's input prefix. That can save work processing repeated instructions, but the model still produces an answer; it doesn't make an old reply valid again. In a real pilot I'd compare fresh and reused answers on a small set of questions under a known policy change. I would only count a reuse as a win if the result still matches the current rule.

**Constraints.** The lifetime is a practice value. This is an in-memory demonstration, not a production cache or a way to verify the current revision. Don't apply this public-answer design to personalised responses. For an analogous boundary in web infrastructure, see [RFC 9111 on HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html); the Python exercise is not an HTTP cache.

### Guard a public fact before reusing it

The original exercise above isolates expiry and the policy revision. Now build a slightly fuller public guide using Python 3.10 or newer. Save the following as `policy_reuse_gate.py` and run `python3 policy_reuse_gate.py`. A policy directory supplies an already-resolved effective revision for each scope. Its generation increases on each activation, even if a previous rule name is reused. The exercise allows three known scope combinations, two languages and a prepared range of one to thirty days; those limits are exercise assumptions, not a universal retailer policy.

A regular dictionary holds verified rule objects. The app does not save generated text. It renders a simple fixed reply after each accepted lookup. Both a loaded rule and a cached hit must match the requested scope and the selected revision. We model a change during the request by returning different directory snapshots at the two reads. No network, embeddings, model calls or actual policy data are involved.

~~~python
"""Offline public-policy cache exercise, with explicit scope and generation checks."""
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Scope:
    market: str
    method: str

@dataclass(frozen=True)
class Revision:
    generation: int
    name: str

@dataclass(frozen=True)
class Rule:
    scope: Scope
    revision: Revision
    days: int

PL = Scope("PL", "shop")
DE = Scope("DE", "shop")
LOCKER = Scope("PL", "locker")
R1 = Revision(1, "r1")
R2 = Revision(2, "r2")
RULES = {
    (PL, R1): Rule(PL, R1, 3),
    (DE, R1): Rule(DE, R1, 5),
    (LOCKER, R1): Rule(LOCKER, R1, 1),
    (PL, R2): Rule(PL, R2, 2),
}

class PublicPolicy:
    def __init__(self, lifetime=60):
        self.saved = {}
        self.lifetime = lifetime

    def ask(self, scope, route, language, now, current, load):
        # The route and scope have already been established by the caller.
        # Never route an individual order into a shared public cache.
        if route != "public-policy":
            return "separate route", None
        if scope not in (PL, DE, LOCKER) or language not in ("en", "pl"):
            return "unverified", None
        rev = current(scope)
        if not isinstance(rev, Revision):
            return "unverified", None

        key = (scope, rev)
        item = self.saved.get(key)
        if item is not None and 0 <= now - item[0] < self.lifetime:
            result, rule = "reused", item[1]
        else:
            result, rule = "loaded", load(scope, rev)
        # Do not trust a mismatched provider response or invalid value.
        # Validate even on a hit, not only when reading the source.
        if (not isinstance(rule, Rule) or rule.scope != scope
                or rule.revision != rev or type(rule.days) is not int
                or not 1 <= rule.days <= 30):
            return "unverified", None
        # Detect a change observed between selection and use.
        # This is NOT atomic with a live business transaction.
        if current(scope) != rev:
            return "unverified", None
        if result == "loaded":
            self.saved[key] = (now, rule)

        # Render after lookup; only the public fact is shared.
        unit = ("day" if rule.days == 1 else "days") if language == "en" else ("dzień" if rule.days == 1 else "dni")
        text = f"Collection period: {rule.days} {unit}." if language == "en" else f"Okres odbioru: {rule.days} {unit}."
        return result, text

def verify():
    checks = 0
    def eq(actual, expected):
        nonlocal checks
        assert actual == expected, (actual, expected)
        checks += 1

    active = {PL: R1, DE: R1, LOCKER: R1}
    reads = []
    def current(scope):
        return active.get(scope)
    def load(scope, rev):
        reads.append((scope, rev))
        return RULES.get((scope, rev))
    cache = PublicPolicy()
    def ask(scope=PL, route="public-policy", language="en", now=0,
            current=current, load=load):
        return cache.ask(scope, route, language, now, current, load)

    eq(ask(), ("loaded", "Collection period: 3 days."))
    eq(len(reads), 1)
    eq(ask(now=59), ("reused", "Collection period: 3 days."))
    eq(ask(now=59, language="pl"), ("reused", "Okres odbioru: 3 dni."))
    eq(len(reads), 1)
    eq(ask(scope=DE, now=59), ("loaded", "Collection period: 5 days."))
    eq(ask(scope=LOCKER, now=59), ("loaded", "Collection period: 1 day."))
    eq(len(reads), 3)
    eq(ask(route="my-order", now=59), ("separate route", None))
    eq(len(reads), 3)
    eq(ask(scope=Scope("UK", "shop")), ("unverified", None))
    eq(ask(language="unknown"), ("unverified", None))
    eq(len(reads), 3)
    eq(ask(current=lambda _: None, now=59), ("unverified", None))
    eq(len(reads), 3)
    active[PL] = R2
    eq(ask(now=59), ("loaded", "Collection period: 2 days."))
    eq(len(reads), 4)
    eq(ask(now=60), ("reused", "Collection period: 2 days."))
    eq(ask(now=119), ("loaded", "Collection period: 2 days."))
    eq(len(reads), 5)

    # A missing new revision is not a licence to reuse the old one.
    active[PL] = Revision(3, "r3")
    eq(ask(now=120), ("unverified", None))
    eq(len(reads), 6)
    eq(len(cache.saved), 4)

    # Source response has to match both scope and revision.
    active[PL] = Revision(4, "r4")
    eq(ask(now=121, load=lambda s, r: Rule(DE, r, 3)), ("unverified", None))
    eq(ask(now=121, load=lambda s, r: Rule(s, R2, 2)), ("unverified", None))
    eq(ask(now=121, load=lambda s, r: Rule(s, r, True)), ("unverified", None))
    eq(ask(now=121, load=lambda s, r: Rule(s, r, 0)), ("unverified", None))
    eq(ask(now=121, load=lambda s, r: Rule(s, r, 31)), ("unverified", None))
    eq(len(cache.saved), 4)

    # A change while loading must not seed a new cache entry.
    def changes_during_load(s, r):
        active[s] = Revision(5, "r5")
        return Rule(s, r, 3)
    eq(ask(now=121, load=changes_during_load), ("unverified", None))
    eq(len(cache.saved), 4)

    # The same rule name may be activated again with a new generation.
    active[PL] = Revision(6, "r1")
    eq(ask(now=122, load=lambda s, r: Rule(s, r, 3)),
       ("loaded", "Collection period: 3 days."))
    eq(ask(now=123), ("reused", "Collection period: 3 days."))

    # A change observed on the HIT path is also a rejection.
    snapshots = iter((active[PL], Revision(7, "r7")))
    eq(ask(now=124, current=lambda _: next(snapshots)), ("unverified", None))
    eq(ask(now=121, load=lambda s, r: None), ("unverified", None))  # clock moved back
    eq(len(cache.saved), 5)
    print(f"{checks} public-policy reuse checks passed.")

if __name__ == "__main__":
    verify()
~~~

**Expected result:** 36 checks pass. At second 59 the same public fact can answer in either language without loading the rule again. A different market or collection method loads a different value. A new effective revision is used before the previous entry expires. A directory failure, mismatched record, invalid day count or observed revision change yields no verified answer. An individual order question leaves the shared public route; the exercise does not implement that private service.

**Challenge:** remove the market or collection method from the key, or remove the effective-revision check before delivering a response. Run the checks again. An incorrect scope or a revision change must fail an expected-result assertion. Next make loading the new revision fail; the previous result must not service the request. Finally, decide whether your application needs an answer cache at all if a cheap structured fact and a fixed template suffice.

**Boundary:** the caller is assumed to obtain the route and scope reliably. The directory snapshots and results are prepared, and there is no atomic consistency, authorisation, wall-clock synchronisation or concurrent invalidation test. The first exercise uses a fixed public answer; the second saves structured public facts. Neither is an example of safe personal-data caching, an HTTP caching implementation or a measured model-performance improvement.

**Further reading and tools.** [RFC 9111, sections 4 and 4.1](https://www.rfc-editor.org/rfc/rfc9111.html#section-4) explains HTTP freshness, validation and cache-key selection. These are useful analogies, not the protocol implemented here. [RedisVL's semantic cache documentation](https://redis.io/docs/latest/develop/ai/redisvl/user_guide/how_to_guides/llmcache/) describes vector-similarity lookup; matching metadata and validating business equivalence remain application responsibilities. RedisVL and a live Redis service are not required by the local exercises. Use [Follow One Request Before You Change the Model](/labs/ai-ready/engineering/observability/) to design measurements before introducing a cache, and [A Citation Is Not the Whole Answer](/labs/ai-ready/engineering/a-citation-is-not-the-whole-answer/) to check whether evidence applies.

**Next:** [Return to Module 4](/labs/ai-ready/video-lessons/#4-engineering-productivity-and-real-adoption).

## Update log

- 2026-12-26: Expanded the spoken lesson to cover three kinds of reuse, scope, effective revisions, final validation, measured benefit, and a new 36-check local exercise with a diagram. Retained the original eight-case exercise.
