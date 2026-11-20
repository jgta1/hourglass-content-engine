"""Build only the selected procedural cues in a project's music-cue-sheet.json. No account or paid call."""
import argparse, hashlib, json, math, struct, wave
from pathlib import Path
from sfx_families import SR, paper_slide, paper_peel, paper_settle, rubber_stamp, graphite, pen_ticks, ui_arrive, ui_latch, highlighter, wood_tick, counter, impact, riser, pulse, air_pass, soft_pop, tick_run, tail, norm
RECIPES={'paper_slide':paper_slide,'paper_peel':paper_peel,'paper_settle':paper_settle,'rubber_stamp':rubber_stamp,'graphite':graphite,'pen_ticks':pen_ticks,'ui_arrive':ui_arrive,'ui_latch':ui_latch,'highlighter':highlighter,'wood_tick':wood_tick,'counter':counter,'impact':impact,'riser':riser,'pulse':pulse,'air_pass':air_pass,'soft_pop':soft_pop,'tick_run':tick_run}
def build(project):
    root=Path(project).resolve();cue=json.loads((root/'music-cue-sheet.json').read_text());plans=[]
    for item in cue.get('sfx',[]):
        if not item.get('recipe'):continue # sourced Foley is a valid alternative
        for field in ('id','file','visible_action_id','material','sync_point','reason'):
            if not isinstance(item.get(field),str) or not item[field].strip():raise ValueError('Incomplete SFX cue: '+field)
        recipe=item['recipe'];seed=item.get('seed');dur=item.get('duration');peak=item.get('peak_dbfs')
        if recipe not in RECIPES or type(seed) is not int:raise ValueError('Unknown recipe or missing integer seed')
        if not isinstance(dur,(int,float)) or not math.isfinite(dur) or not .12<=dur<=5:raise ValueError('Procedural duration must be .12 to 5 seconds')
        if not isinstance(peak,(int,float)) or not math.isfinite(peak) or not -45<=peak<=-12:raise ValueError('Source peak must be -45 to -12 dBFS')
        target=(root/item['file']).resolve()
        if not target.is_relative_to(root/'assets/audio/sfx') or target.suffix!='.wav':raise ValueError('SFX must be a WAV inside assets/audio/sfx')
        plans.append((item,target))
    made=[]
    for item,target in plans:
        recipe=item['recipe'];dur=item['duration'];seed=item['seed'];kwargs={}
        if recipe in ('paper_slide','paper_peel','graphite','highlighter','counter','impact','riser','pulse','air_pass'):kwargs['dur']=dur
        if recipe=='tick_run':kwargs={'dur':dur,'count':int(item.get('count',6))}
        if recipe=='pen_ticks':kwargs={'count':max(1,int(dur/.06)), 'spacing':.06}
        x=RECIPES[recipe](seed,**kwargs);length=round(dur*SR);x=(x+[0.0]*length)[:length];x=tail(norm(x,item['peak_dbfs']),min(.03,dur/4))
        target.parent.mkdir(parents=True,exist_ok=True)
        import io
        buffer=io.BytesIO()
        with wave.open(buffer,'wb') as w:
            w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR)
            w.writeframes(b''.join(struct.pack('<h',int(max(-1,min(1,v))*32767)) for v in x))
        data=buffer.getvalue()
        if target.exists() and target.read_bytes()!=data:raise ValueError('Existing cue differs: use a new versioned file rather than overwriting '+item['file'])
        target.write_bytes(data);made.append({'id':item['id'],'file':item['file'],'recipe':recipe,'seed':seed,'sha256':hashlib.sha256(data).hexdigest(),'duration':dur})
    (root/'sfx-build.json').write_text(json.dumps({'generator':'hourglass_procedural_micro_foley_v1','paid_calls':0,'cues':made,'listening_acceptance':'pending'},indent=2)+'\n')
    return made
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('project');args=p.parse_args()
    try:print(json.dumps({'cues':build(args.project),'paid_calls':0}))
    except (ValueError,OSError,TypeError) as e:print(json.dumps({'ok':False,'error':str(e)}));raise SystemExit(1)
