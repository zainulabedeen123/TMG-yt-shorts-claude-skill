import soundfile as sf, numpy as np, json, pyloudnorm as pyln, scipy.signal as ss
sr=48000; meter=pyln.Meter(sr)
vo,_=sf.read('vo48.wav')
def clip(name,a=None,b=None):
    x,_=sf.read(name); return x[int((a or 0)*sr):int(b*sr) if b else None]
def vou(a,b): return vo[int(a*sr):int(b*sr)].copy()
U=json.load(open('units.json'))
plan=[('th','th1',clip('th_part.wav',0.10)),
      ('vo','u1',vou(*U['u1'])),('vo','u2',vou(*U['u2'])),('vo','u4',vou(*U['u4'])),('vo','u5',vou(*U['u5'])),
      ('th','th2',clip('th_Middel.wav')),
      ('vo','u6',vou(*U['u6'])),('vo','u7',vou(*U['u7'])),('vo','u8',vou(*U['u8'])),
      ('th','th3',clip('th_End.wav')),
      ('vo','u9',vou(*U['u9']))]
gap={('th','vo'):0.10,('vo','vo'):0.12,('vo','th'):0.10}
# voice chain on VO units: highpass + presence, then level-match every segment to -16 LUFS
b,a=ss.butter(2,80/(sr/2),'high')
out=[]; tl=[]; t=0.0; prev=None
def squeeze(x,maxgap=0.28,th=-56):
    h=int(0.01*sr); n=len(x)//h
    e=np.array([20*np.log10(np.sqrt((x[i*h:(i+1)*h]**2).mean())+1e-9) for i in range(n)])
    q=e<th; keep=np.ones(len(x),bool); i=0
    while i<n:
        if q[i]:
            j=i
            while j<n and q[j]: j+=1
            L=(j-i)*h
            if L>maxgap*sr and i>0 and j<n:
                cut=L-int(maxgap*sr); s0=i*h+(L-cut)//2; keep[s0:s0+cut]=False
            i=j
        else: i+=1
    return x[keep]
for kind,name,x in plan:
    if kind=='vo': x=squeeze(x)
    x=ss.lfilter(b,a,x)
    L=meter.integrated_loudness(x); x=x*10**((-16-L)/20)
    f=int(0.006*sr); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f)
    if prev: g=gap[(prev,kind)]; out.append(np.zeros(int(g*sr))); t+=g
    tl.append({'kind':kind,'name':name,'start':round(t,3),'dur':round(len(x)/sr,3)})
    out.append(x); t+=len(x)/sr; prev=kind
y=np.concatenate(out); y=np.concatenate([y,np.zeros(int(0.35*sr))])
sf.write('voice.wav',y,sr); json.dump({'segments':tl,'total':round(len(y)/sr,3)},open('timeline.json','w'),indent=1)
print(json.dumps(tl,indent=0), len(y)/sr)
