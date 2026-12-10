from pathlib import Path
import mido
p=Path(__file__).resolve().parents[1]/'sample_midi'
p.mkdir(exist_ok=True)
mid=mido.MidiFile(type=1,ticks_per_beat=480)
t=mido.MidiTrack();mid.tracks.append(t)
t.append(mido.MetaMessage('track_name',name='Conductor'))
t.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
t.append(mido.MetaMessage('set_tempo',tempo=1000000,time=480))
t.append(mido.MetaMessage('end_of_track',time=480))
t=mido.MidiTrack();mid.tracks.append(t)
t.extend([mido.MetaMessage('track_name',name='Treble'),mido.Message('note_on',channel=0,note=60,velocity=95,time=0),mido.Message('note_on',channel=0,note=64,velocity=79,time=0),mido.Message('note_off',channel=0,note=60,velocity=0,time=480),mido.Message('note_off',channel=0,note=64,velocity=0,time=0),mido.Message('note_on',channel=0,note=67,velocity=70,time=0),mido.Message('note_off',channel=0,note=67,time=480),mido.MetaMessage('end_of_track')])
t=mido.MidiTrack();mid.tracks.append(t)
t.extend([mido.MetaMessage('track_name',name='Bass'),mido.Message('note_on',channel=1,note=48,velocity=91),mido.Message('note_off',channel=1,note=48,time=960),mido.MetaMessage('end_of_track')])
mid.save(p/'two_parts_tempo_chords.mid')
print('saved', (p/'two_parts_tempo_chords.mid').stat().st_size)
