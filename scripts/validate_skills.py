import glob,re,sys
errs=[]
for p in glob.glob('Muse/skills/*/SKILL.md'):
 t=open(p,encoding='utf-8',errors='ignore').read()
 if not re.search(r'^name:',t,re.M): errs.append(p+' missing name')
 if not re.search(r'^description:',t,re.M): errs.append(p+' missing description')
 if 'http' in t and '](http' not in t and 'https://' not in t: errs.append(p+' link format')
print('skills',len(glob.glob('Muse/skills/*/SKILL.md')),'errors',errs)
sys.exit(1 if errs else 0)
