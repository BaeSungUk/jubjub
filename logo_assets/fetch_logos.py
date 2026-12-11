import urllib.request, concurrent.futures, pathlib, json
d=pathlib.Path(__file__).parent
urls={'NVIDIA':'https://cdn.simpleicons.org/nvidia/76B900','ROS2':'https://cdn.simpleicons.org/ros/22314E','YOLO11':'https://cdn.ul.run/i/c9a20486694c3fadd96ec0594fb2d26c.svg','FastAPI':'https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/fastapi/fastapi-original.svg','PostgreSQL':'https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postgresql/postgresql-original.svg','Cloudflare':'https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/cloudflare/cloudflare-original.svg','React':'https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/react/react-original.svg','TypeScript':'https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/typescript/typescript-original.svg','NaverMaps':'https://www.svgrepo.com/download/504642/naver-map.svg','OpenAI':'https://cdn.simpleicons.org/openai/000000'}
def fetch(kv):
 k,u=kv
 try:
  b=urllib.request.urlopen(u,timeout=20).read(); (d/(k+'.svg')).write_bytes(b)
  return k,len(b)
 except Exception as e: return k,str(e)
print(list(concurrent.futures.ThreadPoolExecutor(10).map(fetch,urls.items())))
(d/'sources.json').write_text(json.dumps(urls,indent=2))
