python3 - <<'P'
import re
s=open('/home/claude/v2/index.html').read();x=re.findall(r'<script>(.*?)</script>',s,re.S)[-1];open('/tmp/lw/x.js','w').write(x)
P
node --check /tmp/lw/x.js 2>&1 | cut -c1-600 | head -8
