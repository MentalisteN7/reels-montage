"""Son des stories 10K : son direct des rushes d'ORIGINE, coupé à l'échantillon (pas l'audio Remotion), fondus 8 ms,
gain par plan (stories.json), normalisé -16 LUFS. Puis mux avec la vidéo muette rendue par Remotion.
python src/episodes/stories10k/build_audio.py <id> <video_muette.mp4> <sortie.mp4>"""
import glob, json, os, subprocess as sp, sys
import numpy as np
import soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r'D:\Harrison\Influencer\Guest-Lunch\10k'
SR = 48000
data = json.load(open(os.path.join(HERE, 'stories.json'), encoding='utf-8'))


def orig(src):
    b = os.path.basename(src)
    hits = glob.glob(os.path.join(ROOT, '02 RUSHES*', b)) + glob.glob(os.path.join(ROOT, '02 RUSHES*', '*', b))
    if not hits:
        raise SystemExit('original introuvable : ' + b)
    return hits[0]


def seg(path, t0, dur):
    r = sp.run(['ffmpeg', '-v', 'error', '-ss', f'{t0:.3f}', '-t', f'{dur:.3f}', '-i', path, '-vn', '-ac', '2', '-ar', str(SR),
                '-f', 'f32le', '-'], capture_output=True, check=True)
    a = np.frombuffer(r.stdout, np.float32).reshape(-1, 2)
    n = int(round(dur * SR))
    out = np.zeros((n, 2), np.float32)
    out[:min(n, len(a))] = a[:n]
    return out


def main(sid, vid, dst):
    parts = []
    for c in data['stories'][sid]['clips']:
        n = int(round(round(c['dur'] * 30) / 30 * SR))  # même grille que les images Remotion
        if 'src' not in c:
            parts.append(np.zeros((n, 2), np.float32)); continue
        a = seg(orig(c['src']), c['in'], n / SR) * c.get('vol', 1.0)
        f = int(0.008 * SR)
        ramp = np.linspace(0, 1, f, dtype=np.float32)[:, None]
        a[:f] *= ramp; a[-f:] *= ramp[::-1]
        if c.get('sfx'):  # son ajouté (Harry : dernier rush gagnants muet + un son)
            s = seg(os.path.join(HERE, '..', '..', '..', 'public', 'sfx', c['sfx']), 0, n / SR) * c.get('sfx_vol', 1.0)
            a = a + s
        parts.append(a)
        if c.get('hold'):  # arrêt sur image : silence (le son du rush ne continue pas sur une image figée)
            parts.append(np.zeros((int(round(round(c['hold'] * 30) / 30 * SR)), 2), np.float32))
    tmp = dst.replace('.mp4', '_raw.wav')
    sf.write(tmp, np.concatenate(parts), SR)
    sp.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', tmp, '-filter_complex', '[1]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[a]',
            '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k', '-shortest', dst], check=True)
    os.remove(tmp)
    print('ok', dst)


if __name__ == '__main__':
    main(*sys.argv[1:4])
