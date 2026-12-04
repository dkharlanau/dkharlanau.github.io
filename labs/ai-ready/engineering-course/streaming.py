"""Module 02: bounded NDJSON assembly over local HTTP; no model required."""
import argparse
import http.client
import json
import time
import unittest
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread

LIMIT = 65536
MAX_FRAMES = 256


class StreamFailure(Exception):
    pass


class HTTPFailure(StreamFailure):
    def __init__(self, status, retry_after):
        super().__init__(f'HTTP_{status}')
        self.status = status
        self.retry_after = retry_after


def strict_json(raw):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise StreamFailure('DUPLICATE_KEY')
            result[key] = value
        return result

    def constant(_):
        raise StreamFailure('INVALID_JSON')

    try:
        return json.loads(raw.decode('utf-8'), object_pairs_hook=pairs,
                          parse_constant=constant)
    except (ValueError, RecursionError) as exc:
        raise StreamFailure('INVALID_JSON') from exc


def assemble(response):
    if response.status != 200:
        raise HTTPFailure(response.status, response.headers.get_all('Retry-After', []))
    if response.getheader('Content-Type', '').split(';')[0].strip().lower() != 'application/x-ndjson':
        raise StreamFailure('CONTENT_TYPE')
    length = response.getheader('Content-Length')
    transfer = response.getheader('Transfer-Encoding')
    if length is not None:
        if transfer is not None or not length.isascii() or not length.isdecimal() or len(length) > 10:
            raise StreamFailure('FRAMING')
        length = int(length)
        if length > LIMIT:
            raise StreamFailure('RESPONSE_LIMIT')
    elif transfer is None or transfer.lower() != 'chunked':
        raise StreamFailure('FRAMING')
    parts, frames, done = [], 0, False
    for line in lines(response, length):
        frames += 1
        if frames > MAX_FRAMES:
            raise StreamFailure('RESPONSE_LIMIT')
        if done:
            raise StreamFailure('AFTER_DONE')
        event = strict_json(line)
        if not isinstance(event, dict):
            raise StreamFailure('ENVELOPE')
        if 'error' in event:
            raise StreamFailure('PROVIDER_ERROR')
        message = event.get('message')
        if (type(event.get('done')) is not bool or not isinstance(message, dict)
                or message.get('role') != 'assistant' or not isinstance(message.get('content'), str)
                or message.get('tool_calls')):
            raise StreamFailure('ENVELOPE')
        parts.append(message['content'])
        done = event['done']
        if done and event.get('done_reason') != 'stop':
            raise StreamFailure('INCOMPLETE_GENERATION')
    if not done:
        raise StreamFailure('NO_DONE')
    # A complete stream is still only a proposal. No partial output is returned.
    return ''.join(parts), frames


def lines(response, length):
    pending, size = b'', 0
    while True:
        block = response.read1(min(4096, LIMIT - size + 1))
        if not block:
            break
        size += len(block)
        if size > LIMIT:
            raise StreamFailure('RESPONSE_LIMIT')
        *complete, pending = (pending + block).split(b'\n')
        yield from complete
    if length is not None and size != length:
        raise StreamFailure('INCOMPLETE_HTTP')
    if pending:
        raise StreamFailure('INCOMPLETE_LINE')


def fetch(payload, port, timeout=2):
    conn = http.client.HTTPConnection('127.0.0.1', port, timeout=timeout)
    try:
        conn.request('POST', '/api/chat', json.dumps({**payload, 'stream': True}),
                     {'Content-Type': 'application/json'})
        with conn.getresponse() as response:
            return assemble(response)
    except TimeoutError as exc:
        raise StreamFailure('TIMEOUT') from exc
    except (OSError, http.client.HTTPException) as exc:
        raise StreamFailure('TRANSPORT') from exc
    finally:
        conn.close()


def frame(content='', done=False, reason='stop'):
    event = {'message': {'role': 'assistant', 'content': content}, 'done': done}
    if done:
        event['done_reason'] = reason
    return json.dumps(event, ensure_ascii=False).encode('utf-8') + b'\n'


PROPOSAL = '{"status":"MISMATCH","evidence":["record:100"]}'
PREFIX = frame(PROPOSAL[:15]) + frame(PROPOSAL[15:])
GOOD = PREFIX + frame(done=True)
CASES = {
    'ok': (GOOD, None), 'no-done': (PREFIX, 'NO_DONE'),
    'length': (PREFIX + frame(done=True, reason='length'), 'INCOMPLETE_GENERATION'),
    'late': (GOOD + frame('late'), 'AFTER_DONE'),
    'partial-line': (GOOD[:-1], 'INCOMPLETE_LINE'),
    'provider-error': (PREFIX + b'{"error":"failed"}\n', 'PROVIDER_ERROR'),
    'duplicate': (b'{"done":false,"done":true}\n', 'DUPLICATE_KEY'),
    'bad-utf8': (b'\xff\n', 'INVALID_JSON'),
    'oversize': (b'x' * (LIMIT + 1), 'RESPONSE_LIMIT'),
    'too-many': (frame() * MAX_FRAMES + frame(done=True), 'RESPONSE_LIMIT'),
}


@contextmanager
def server(body, *, chunked=False, truncate=False, status=200, media='application/x-ndjson',
           responses=None, observed=None, interval=0, observed_times=None):
    # Test fixture only: count requests at the server, not in the client report.
    script = iter(responses) if responses is not None else None
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            if self.path != '/api/chat' or payload.get('stream') is not True:
                self.send_error(400)
                return
            code, data, *retry_fields = (status, body) if script is None else next(script, (500, b'exhausted'))
            if observed is not None:
                observed.append(code)
            if observed_times is not None:
                observed_times.append(time.monotonic())
            self.send_response(code)
            for value in (retry_fields[0] if retry_fields else []):
                self.send_header('Retry-After', value)
            self.send_header('Content-Type', media)
            if chunked:
                self.send_header('Transfer-Encoding', 'chunked')
            else:
                self.send_header('Content-Length', str(len(data) + int(truncate)))
            self.end_headers()
            try:
                # Split at arbitrary byte boundaries, not at JSON lines.
                for start in range(0, len(data), 17):
                    if start and interval:
                        time.sleep(interval)
                    piece = data[start:start + 17]
                    self.wfile.write((f'{len(piece):x}\r\n'.encode() + piece + b'\r\n') if chunked else piece)
                if chunked and not truncate:
                    self.wfile.write(b'0\r\n\r\n')
            except (BrokenPipeError, ConnectionResetError):
                pass

        def log_message(self, *args):
            pass

    with HTTPServer(('127.0.0.1', 0), Handler) as httpd:
        thread = Thread(target=httpd.serve_forever, kwargs={'poll_interval': 0.01}, daemon=True)
        thread.start()
        try:
            yield httpd.server_port
        finally:
            httpd.shutdown()
            thread.join()


def demo(name):
    with server(CASES[name][0]) as port:
        try:
            content, frames = fetch({'model': 'scripted', 'messages': []}, port)
            return {'stream': 'COMPLETE', 'frames': frames, 'content': content}
        except StreamFailure as exc:
            return {'stream': 'REJECTED', 'reason': str(exc)}


class Tests(unittest.TestCase):
    def test_cases(self):
        for name, (_, expected) in CASES.items():
            with self.subTest(name=name):
                result = demo(name)
                if expected is None:
                    self.assertEqual(result, {'stream': 'COMPLETE', 'frames': 3, 'content': PROPOSAL})
                else:
                    self.assertEqual(result, {'stream': 'REJECTED', 'reason': expected})

    def test_chunked_unicode(self):
        with server(frame('café 中文') + frame(done=True), chunked=True) as port:
            self.assertEqual(fetch({}, port), ('café 中文', 2))

    def test_truncated_transport(self):
        for chunked, expected in ((False, 'INCOMPLETE_HTTP'), (True, 'TRANSPORT')):
            with self.subTest(chunked=chunked), server(GOOD, chunked=chunked, truncate=True) as port:
                with self.assertRaisesRegex(StreamFailure, expected):
                    fetch({}, port)

    def test_status_and_media(self):
        for status, media, expected in ((503, 'application/x-ndjson', 'HTTP_503'),
                                        (200, 'application/json', 'CONTENT_TYPE')):
            with server(GOOD, status=status, media=media) as port:
                with self.assertRaisesRegex(StreamFailure, expected):
                    fetch({}, port)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--self-test', action='store_true')
    parser.add_argument('--scenario', choices=CASES, default='ok')
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[__file__])
    else:
        print(json.dumps(demo(args.scenario), indent=2))
