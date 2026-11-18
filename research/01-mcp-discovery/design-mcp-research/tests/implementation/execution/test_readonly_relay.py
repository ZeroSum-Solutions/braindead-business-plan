"""Synthetic HTTP checks: denied calls must never reach the upstream server."""
import json
import threading
import unittest
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from readonly_relay import make_handler


class RelayTests(unittest.TestCase):
    def setUp(self):
        self.received = []
        received = self.received
        class Upstream(BaseHTTPRequestHandler):
            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                received.append((body, self.headers.get('Host'), self.headers.get('Authorization')))
                if body['method'] == 'tools/list':
                    result = {'tools': [{'name': 'search_library'}, {'name': 'save_reference'}]}
                else:
                    result = {'content': [{'type': 'text', 'text': 'ok'}]}
                data = json.dumps({'jsonrpc': '2.0', 'id': body.get('id'), 'result': result}).encode()
                self.send_response(200); self.send_header('Content-Type','application/json')
                self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
            def log_message(self, *args):
                pass
        self.upstream = ThreadingHTTPServer(('127.0.0.1', 0), Upstream)
        self.target = f'http://127.0.0.1:{self.upstream.server_port}/mcp'
        self.relay = ThreadingHTTPServer(('127.0.0.1', 0), make_handler({'/design/mcp': (self.target, 'search_library')}))
        for server in [self.upstream, self.relay]:
            threading.Thread(target=server.serve_forever, daemon=True).start()

    def tearDown(self):
        for server in [self.relay, self.upstream]:
            server.shutdown(); server.server_close()

    def rpc(self, method, params):
        data = json.dumps({'jsonrpc':'2.0','id':1,'method':method,'params':params}).encode()
        try:
            with urllib.request.urlopen(urllib.request.Request(
                f'http://127.0.0.1:{self.relay.server_port}/design/mcp',data,
                {'Content-Type':'application/json','Host':'host.docker.internal:14465'})) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            self.fail(f'Relay failed HTTP {e.code}, expected MCP response')

    def test_catalog_only_contains_allowed_search(self):
        result=self.rpc('tools/list',{})
        self.assertEqual([t['name'] for t in result['result']['tools']], ['search_library'])

    def test_write_rejected_without_upstream_dispatch(self):
        result=self.rpc('tools/call',{'name':'save_reference','arguments':{'url':'https://example.invalid'}})
        self.assertIn('error',result)
        self.assertEqual(self.received,[])

    def test_unknown_protocol_method_rejected_without_dispatch(self):
        result=self.rpc('resources/write',{})
        self.assertIn('error',result)
        self.assertEqual(self.received,[])

    def test_allowed_read_and_canonical_upstream_host(self):
        result=self.rpc('tools/call',{'name':'search_library','arguments':{'query':'dashboard','limit':3}})
        self.assertIn('result',result)
        self.assertEqual(len(self.received),1)
        self.assertEqual(self.received[0][1],self.target.split('/')[2])

    def test_bad_query_rejected_without_dispatch(self):
        result=self.rpc('tools/call',{'name':'search_library','arguments':{'query':{'$inject':'bad'}}})
        self.assertIn('error',result)
        self.assertEqual(self.received,[])


if __name__ == '__main__':
    unittest.main()
