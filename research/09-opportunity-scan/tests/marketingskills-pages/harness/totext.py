import re,html,sys
t=open(sys.argv[1]).read()
b=re.sub(r'<script[\s\S]*?</script>|<style[\s\S]*?</style>','',t)
b=re.sub(r'<(h[1-3]|p|li|tr|summary|dt|dd|time|div)[^>]*>',r'\n',b)
print(re.sub(r'\n\s*\n+','\n',html.unescape(re.sub(r'<[^>]+>','',b))))
