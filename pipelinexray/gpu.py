import bpy,sys,time
p=bpy.context.preferences.addons['cycles'].preferences;S=bpy.context.scene;used=None
for t in('OPTIX','CUDA','HIP','ONEAPI'):
    try:
        p.compute_device_type=t;p.refresh_devices();g=[d for d in p.devices if d.type==t]
        if g:
            for d in p.devices:d.use=d.type==t
            used=t;print('GPU:',t,[d.name for d in g]);break
    except Exception:pass
S.cycles.device='GPU' if used else 'CPU'
if used=='OPTIX':
    try:S.cycles.denoiser='OPTIX'
    except Exception:pass
if not used:print('VIDEOKARTA TOPILMADI / GPU NOT FOUND - CPU')
a=sys.argv[sys.argv.index('--')+1:]
S.render.use_overwrite=False;S.render.use_persistent_data=True
if a[0]=='test':
    for f in(200,430):
        t=time.time();S.frame_set(f);S.render.filepath=f'//sinov_{f}.png';S.render.use_overwrite=True;bpy.ops.render.render(write_still=True);print('SINOV KADR',f,round(time.time()-t,1),'sekund')
else:
    S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=96;S.render.filepath='//kadrlar/k_####';bpy.ops.render.render(animation=True);print('TAYYOR')
