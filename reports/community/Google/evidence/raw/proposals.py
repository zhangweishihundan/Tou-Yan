s=open(r'<repo>\01-进行中\投研\AI_Berkshire_谷歌跑通_20261218\raw\def14a_2026.txt',encoding='utf-8').read()
import re
# proposals list
for kw in ['Proposal 1','Proposal 2','Proposal 3','Proposal 4','Proposal 5','Proposal 6','Proposal 7','Proposal 8','Proposal 9','Proposal 10']:
    i=s.find(kw)
    if i>0: print(i, s[i:i+160].replace("\n"," ")[:160])
