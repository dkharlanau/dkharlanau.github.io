"""Loopback token-event experiment, not an Ollama/OpenAI-compatible API."""
import argparse
import http.client
import json
import sys
import unittest
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

PROMPT = ('Compare source and target. Reply with exactly one label: MATCH, MISMATCH, INSUFFICIENT.'
          ' If either value is null, choose INSUFFICIENT. Otherwise choose MATCH for equal values'
          ' and MISMATCH for unequal values.\n{"source": 1, "target": 0}')
MAX_TOKENS = 16
MAX_LINE = 4096


def receive(response, budget, *, close_early=False):
    """Accept a terminal receipt only after consuming the complete HTTP body."""
    if (response.status != 200 or response.getheader('Content-Type') != 'application/x-ndjson'
            or response.getheader('Transfer-Encoding') != 'chunked'
            or response.getheader('Content-Length') is not None):
        raise ValueError('HTTP_CONTRACT')
    ids, terminal = [], None
    while True:
        line = response.readline(MAX_LINE + 1)
        if not line:
            break
        if len(line) > MAX_LINE or not line.endswith(b'\n') or terminal is not None:
            raise ValueError('FRAME')
        event = json.loads(line)
        if not isinstance(event, dict):
            raise ValueError('EVENT')
        if set(event) == {'token'}:
            token = event['token']
            if type(token) is not int or token < 0 or len(ids) >= budget:
                raise ValueError('TOKEN')
            ids.append(token)
            if close_early:
                return {'state': 'CLIENT_CLOSED', 'received_tokens': len(ids), 'usage': None}
        elif set(event) == {'reason', 'text', 'prompt_tokens', 'output_tokens'}:
            if (event['reason'] not in ('stop', 'length') or not isinstance(event['text'], str)
                    or type(event['prompt_tokens']) is not int or not 1 <= event['prompt_tokens'] <= 256
                    or type(event['output_tokens']) is not int or not ids
                    or event['output_tokens'] != len(ids)
                    or (event['reason'] == 'length' and len(ids) != budget)):
                raise ValueError('USAGE_OR_TERMINAL')
            terminal = event
        else:
            raise ValueError('EVENT')
    if terminal is None:
        raise ValueError('NO_TERMINAL')
    return {'state': 'COMPLETE' if terminal['reason'] == 'stop' else 'INCOMPLETE',
            'received_tokens': len(ids), 'usage': {'prompt_tokens': terminal['prompt_tokens'],
            'output_tokens': terminal['output_tokens']},
            'text': terminal['text'] if terminal['reason'] == 'stop' else None}


@contextmanager
def server(tokens, decode, prompt_tokens, stops, observations):
    """One fixed synthetic task; loopback only. Not a public serving endpoint."""
    class Handler(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        timeout = 5

        def do_POST(self):
            self.close_connection = True
            try:
                length = int(self.headers.get('Content-Length', '0'))
                if self.path != '/probe' or not 1 <= length <= 128:
                    raise ValueError('request')
                request = json.loads(self.rfile.read(length))
                if not isinstance(request, dict) or set(request) != {'max_new_tokens'}:
                    raise ValueError('request')
                budget = request['max_new_tokens']
                if type(budget) is not int or not 1 <= budget <= MAX_TOKENS:
                    raise ValueError('budget')
            except (ValueError, OSError):
                self.send_error(400)
                return
            ids = []
            observation = {'generated_tokens': 0, 'terminal_written': False, 'disconnect_seen': False}
            observations.append(observation)
            self.send_response(200)
            self.send_header('Content-Type', 'application/x-ndjson')
            self.send_header('Transfer-Encoding', 'chunked')
            self.send_header('Connection', 'close')
            self.end_headers()

            def emit(event):
                body = json.dumps(event).encode() + b'\n'
                self.wfile.write(f'{len(body):x}\r\n'.encode() + body + b'\r\n')
                self.wfile.flush()

            try:
                for token in tokens(budget):
                    ids.append(token)
                    observation['generated_tokens'] = len(ids)
                    emit({'token': token})
                    if token in stops or len(ids) == budget:
                        break
                if not ids or (ids[-1] not in stops and len(ids) != budget):
                    raise ValueError('generator stopped without reason')
                emit({'reason': 'stop' if ids[-1] in stops else 'length', 'text': decode(ids),
                      'prompt_tokens': prompt_tokens, 'output_tokens': len(ids)})
                self.wfile.write(b'0\r\n\r\n')
                self.wfile.flush()
                observation['terminal_written'] = True
            except (BrokenPipeError, ConnectionResetError, TimeoutError):
                observation['disconnect_seen'] = True

        def log_message(self, *args):
            pass

    with HTTPServer(('127.0.0.1', 0), Handler) as httpd:
        thread = Thread(target=httpd.serve_forever, kwargs={'poll_interval': .01}, daemon=True)
        thread.start()
        try:
            yield httpd.server_port
        finally:
            httpd.shutdown()
            thread.join()


def call(port, budget, close_early=False):
    with_connection = http.client.HTTPConnection('127.0.0.1', port, timeout=15)
    try:
        with_connection.request('POST', '/probe', json.dumps({'max_new_tokens': budget}),
                                {'Content-Type': 'application/json'})
        with with_connection.getresponse() as response:
            return receive(response, budget, close_early=close_early)
    finally:
        with_connection.close()


def experiment(tokens, decode, prompt_tokens, stops):
    observations, rows = [], []
    with server(tokens, decode, prompt_tokens, stops, observations) as port:
        for name, budget, early in (('normal', MAX_TOKENS, False), ('one-token', 1, False),
                                    ('client-close', MAX_TOKENS, True)):
            rows.append({'case': name, **call(port, budget, early)})
    return {'client': rows, 'server': observations}


def run():
    import torch
    import transformers
    from pathlib import Path
    from huggingface_hub import snapshot_download
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from pretrained_probe import MODEL, REVISION, verify_weights

    torch.set_num_threads(2)
    folder = Path(snapshot_download(MODEL, revision=REVISION, token=False,
                                   allow_patterns=['*.json', '*.jinja', 'model.safetensors']))
    digest = verify_weights(folder / 'model.safetensors')
    tokenizer = AutoTokenizer.from_pretrained(folder, trust_remote_code=False, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(folder, trust_remote_code=False,
                                                local_files_only=True, use_safetensors=True,
                                                torch_dtype=torch.float32).eval()
    inputs = tokenizer.apply_chat_template([{'role': 'user', 'content': PROMPT}], tokenize=True,
                                           add_generation_prompt=True, return_dict=True, return_tensors='pt')
    initial = inputs['input_ids']
    width = initial.shape[1]
    eos = model.generation_config.eos_token_id
    stops = {eos} if isinstance(eos, int) else set(eos or [])
    if not stops or not 1 <= width <= 256:
        raise ValueError('model contract')

    def tokens(budget):
        # Intentionally recompute the prefix: this is a transport lab, not a speed benchmark.
        prefix = initial
        with torch.inference_mode():
            for _ in range(budget):
                logits = model(input_ids=prefix, use_cache=False).logits[:, -1, :]
                if not torch.isfinite(logits).all():
                    raise ValueError('non-finite logits')
                token = logits.argmax(dim=-1, keepdim=True)
                prefix = torch.cat((prefix, token), dim=1)
                yield token.item()

    return {'kind': 'pretrained_loopback_token_events', 'model': MODEL, 'revision': REVISION,
            'weights_sha256': digest, 'torch': torch.__version__, 'transformers': transformers.__version__,
            **experiment(tokens, lambda ids: tokenizer.decode(ids, skip_special_tokens=True), width, stops)}


class Tests(unittest.TestCase):
    def test_real_http_fixture(self):
        report = experiment(lambda budget: iter([7, 8, 9][:budget]), lambda _: 'MATCH', 11, {9})
        complete, capped, closed = report['client']
        self.assertEqual(complete['state'], 'COMPLETE')
        self.assertEqual(complete['usage'], {'prompt_tokens': 11, 'output_tokens': 3})
        self.assertEqual(complete['text'], 'MATCH')  # Transport success, wrong business label.
        self.assertEqual(capped['state'], 'INCOMPLETE')
        self.assertEqual(capped['usage']['output_tokens'], 1)
        self.assertIsNone(capped['text'])
        self.assertEqual(closed, {'case': 'client-close', 'state': 'CLIENT_CLOSED',
                                  'received_tokens': 1, 'usage': None})
        self.assertEqual([r['generated_tokens'] for r in report['server'][:2]], [3, 1])
        self.assertTrue(all(r['terminal_written'] for r in report['server'][:2]))
        self.assertIn(report['server'][2]['generated_tokens'], (1, 2, 3))

    def test_terminal_witness(self):
        from io import BytesIO
        terminal = {'reason': 'stop', 'text': 'MATCH', 'prompt_tokens': 11, 'output_tokens': 1}
        for events, error in (([{'token': 7}], 'NO_TERMINAL'),
                              ([{'token': 7}, {**terminal, 'output_tokens': 2}], 'USAGE_OR_TERMINAL'),
                              ([{'token': 7}, terminal, {'token': 8}], 'FRAME'),
                              ([{'token': True}, terminal], 'TOKEN')):
            class Response(BytesIO):
                status = 200
                def getheader(self, name):
                    return {'Content-Type': 'application/x-ndjson', 'Transfer-Encoding': 'chunked'}.get(name)
            body = b''.join(json.dumps(event).encode() + b'\n' for event in events)
            with self.subTest(error=error), self.assertRaisesRegex(ValueError, error):
                receive(Response(body), 16)

    def test_bad_budget_does_not_generate(self):
        observations = []
        with server(lambda _: iter([9]), str, 11, {9}, observations) as port:
            with self.assertRaisesRegex(ValueError, 'HTTP_CONTRACT'):
                call(port, 17)
        self.assertEqual(observations, [])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]], verbosity=2)
    else:
        print(json.dumps(run(), indent=2, allow_nan=False))
