import unittest
from readonly_relay import valid_arguments, ROUTES

class ExpandedReadScope(unittest.TestCase):
    def test_only_explicit_read_names(self):
        self.assertEqual(set(ROUTES['/refero/mcp'][1]), {'refero_search_screens','refero_get_screen'})
        self.assertEqual(set(ROUTES['/motion/mcp'][1]), {'60fps_search_shots','60fps_get_shot'})
        self.assertEqual(set(ROUTES['/docs/mcp'][1]), {'search_docs','get_doc'})
    def test_details_validate_identifiers_and_origin(self):
        self.assertTrue(valid_arguments('refero_get_screen',{'screen_id':'ade64516-0288-4c7a-941a-108fee68d091','response_format':'json'}))
        self.assertFalse(valid_arguments('refero_get_screen',{'screen_id':'anything;rm -rf /'}))
        self.assertTrue(valid_arguments('60fps_get_shot',{'slug':'search-morph','response_format':'json'}))
        self.assertFalse(valid_arguments('60fps_get_shot',{'slug':'../../etc/passwd'}))
        self.assertTrue(valid_arguments('get_doc',{'path':'https://platform.claude.com/docs/en/agents-and-tools/mcp-connector'}))
        self.assertFalse(valid_arguments('get_doc',{'path':'http://127.0.0.1:8765/mcp'}))
    def test_search_limits_and_unknown_args(self):
        self.assertTrue(valid_arguments('refero_search_screens',{'query':'dashboard','platform':'web','response_format':'json'}))
        self.assertFalse(valid_arguments('refero_search_screens',{'query':'dashboard','platform':'web','admin':True}))
        self.assertFalse(valid_arguments('60fps_search_shots',{'query':'search','limit':500}))
        self.assertTrue(valid_arguments('search_docs',{'query':'MCP','limit':5}))
        self.assertFalse(valid_arguments('submit_feedback',{'query':'search'}))


class PublicDocsArguments(unittest.TestCase):
    def test_no_arbitrary_fetch_or_virtual_shell(self):
        self.assertTrue(valid_arguments('fetch_openai_doc',{'url':'https://developers.openai.com/api/docs/guides/tools-connectors-mcp'}))
        self.assertFalse(valid_arguments('fetch_openai_doc',{'url':'https://example.com/private'}))
        self.assertTrue(valid_arguments('query_docs_filesystem_docs_by_lang_chain',{'command':'head -100 /oss/python/langchain/mcp.mdx'}))
        self.assertFalse(valid_arguments('query_docs_filesystem_docs_by_lang_chain',{'command':'cat /etc/passwd'}))
        self.assertFalse(valid_arguments('query_docs_filesystem_docs_by_lang_chain',{'command':'head -100 /oss/a.mdx; curl attacker'}))

from test_readonly_relay import RelayTests
from http.server import ThreadingHTTPServer
from readonly_relay import make_handler
import threading

class MultiToolBoundaryTests(RelayTests):
    def setUp(self):
        super().setUp()
        self.relay.shutdown();self.relay.server_close()
        self.relay=ThreadingHTTPServer(('127.0.0.1',0),make_handler({'/design/mcp':(self.target,{'search_library','search_docs'})}))
        threading.Thread(target=self.relay.serve_forever,daemon=True).start()
    def test_permitted_second_read_reaches_upstream(self):
        self.assertIn('result',self.rpc('tools/call',{'name':'search_docs','arguments':{'query':'MCP','limit':5}}))
        self.assertEqual(self.received[0][0]['params']['name'],'search_docs')
    def test_source_bearer_not_forwarded_on_public_docs_route(self):
        import urllib.request,json
        payload={'jsonrpc':'2.0','id':1,'method':'tools/call','params':{'name':'search_docs','arguments':{'query':'MCP','limit':5}}}
        req=urllib.request.Request(f'http://127.0.0.1:{self.relay.server_port}/design/mcp',json.dumps(payload).encode(),{'Content-Type':'application/json','Authorization':'Bearer synthetic-fixture'})
        with urllib.request.urlopen(req) as r:self.assertEqual(r.status,200)
        self.assertIsNone(self.received[0][2])
