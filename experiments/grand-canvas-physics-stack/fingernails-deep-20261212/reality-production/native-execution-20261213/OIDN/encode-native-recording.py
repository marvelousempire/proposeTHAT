"""Encode held, already rendered samples; do not invent motion frames."""
from pathlib import Path
import hashlib, json, subprocess, time
ROOT=Path(__file__).resolve().parent
seq=ROOT/'window-motion'
receipt=seq/'receipt.json'
r=json.loads(receipt.read_text())
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
frames=sorted(r['frames'],key=lambda f:f['frame'])
assert len(frames)==41 and frames[0]['frame']==1 and frames[-1]['frame']==240
for f in frames:
    assert sha(Path(f['outputPng']))==f['outputSha256']
stage=seq/'encoding-frames';stage.mkdir(exist_ok=True)
timeline=[]
for n in range(1,241):
    f=max((f for f in frames if f['frame']<=n),key=lambda f:f['frame'])
    dst=stage/f'{n:03d}.png'
    if dst.exists() or dst.is_symlink(): dst.unlink()
    dst.symlink_to(Path(f['outputPng']).resolve())
    timeline.append({'presentationFrame':n,'sourceFrame':f['frame'],'sourcePngSha256':f['outputSha256']})
out=seq/'Window-Actual-Native-Run-Denoised.mp4'
assert not out.exists(),'Preserve earlier video outputs.'
cmd=['ffmpeg','-hide_banner','-loglevel','warning','-framerate','24','-start_number','1','-i',str(stage/'%03d.png'),'-frames:v','240','-an','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',str(out)]
t=time.perf_counter();p=subprocess.run(cmd,capture_output=True,text=True);elapsed=time.perf_counter()-t
(seq/'video-encode.log').write_text(p.stdout+p.stderr)
assert p.returncode==0,p.stderr
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=width,height,r_frame_rate,nb_read_frames,duration:format=duration','-of','json',str(out)]))
s=probe['streams'][0]
assert s['nb_read_frames']=='240' and s['r_frame_rate']=='24/1'
assert abs(float(s['duration'])-10)<1e-6 and (s['width'],s['height'])==(640,400)
record={'schema':'dream-machine.native-sampled-video/v1','sourceReceiptSha256':sha(receipt),'sourceFrameCount':41,'source':'Actual native Cycles16sample images followed by actual OIDN CPU LDR/sRGB processing','output':{'file':out.name,'sha256':sha(out),'bytes':out.stat().st_size},'command':cmd,'returnCode':p.returncode,'encodeWallSeconds':elapsed,'ffmpegVersion':subprocess.check_output(['ffmpeg','-version'],text=True).splitlines()[0],'probe':probe,'presentationFrames':240,'presentationFps':24,'durationSeconds':10,'timing':'Hold the most recent actual source sample until the next sample. No interpolated or generated in-between image.','timeline':timeline,'realTimeSimulation':False,'temporalDenoisingQualified':False,'audioIncluded':False,'physicalAccuracyQualified':False}
(seq/'video-receipt.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({k:record[k] for k in ['output','sourceFrameCount','durationSeconds','encodeWallSeconds']}))
