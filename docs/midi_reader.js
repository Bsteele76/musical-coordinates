/* Musical Coordinates MIDI 1.0 reader. Offline, dependency-free.
 * SMF types 0/1, PPQ timing, running status, tempo changes, track/channel note pairs.
 * Note-off timing is faithfully retained; damper-pedal (CC64) playback is not modeled.
 * Copyright 2026 Musical Coordinates contributors. */
(function (root, factory) {
  const api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.MusicalMIDI = api;
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  'use strict';
  const MAX_BYTES = 3 * 1024 * 1024;
  const MAX_NOTES = 30000;
  const DEFAULT_MPQN = 500000;
  const MAX_TRACKS = 128;
  function parse(source) {
    let data;
    if (source instanceof Uint8Array) data = source;
    else if (source instanceof ArrayBuffer) data = new Uint8Array(source);
    else if (ArrayBuffer.isView(source)) data = new Uint8Array(source.buffer, source.byteOffset, source.byteLength);
    else throw new Error('Choose a Standard MIDI File (.mid or .midi).');
    if (data.length > MAX_BYTES) throw new Error('MIDI file is too large for this teaching viewer (limit 3 MB).');
    let cursor = 0;
    function need(n, end = data.length) {
      if (cursor + n > end) throw new Error('Truncated or invalid MIDI file.');
    }
    function byte(end) { need(1, end); return data[cursor++]; }
    function u16(end) { return (byte(end) << 8) | byte(end); }
    function u32(end) { return (byte(end) * 0x1000000) + (byte(end) << 16) + (byte(end) << 8) + byte(end); }
    function chunkId(end) { need(4, end); let s=''; for (let i=0;i<4;i++) s+=String.fromCharCode(byte(end)); return s; }
    function vlq(end) { let result=0; for(let i=0;i<4;i++) { const b=byte(end); result = result*128 + (b&0x7f); if(!(b&0x80)) return result; } throw new Error('Invalid MIDI variable-length integer.'); }
    function decode(bytes) {
      try { return typeof TextDecoder !== 'undefined' ? new TextDecoder('utf-8', {fatal:false}).decode(bytes).replace(/[\x00-\x1f\x7f]/g,' ').trim().slice(0,100) : Array.from(bytes).map(x=>x>=32&&x<127?String.fromCharCode(x):' ').join('').trim().slice(0,100); }
      catch (_) { return ''; }
    }
    if (chunkId() !== 'MThd') throw new Error('Not a Standard MIDI File: MThd header was not found.');
    const headerLength = u32();
    if (headerLength < 6 || cursor + headerLength > data.length) throw new Error('Invalid MIDI header length.');
    const headerEnd = cursor + headerLength;
    const format = u16(headerEnd), nTracks = u16(headerEnd), division = u16(headerEnd);
    cursor=headerEnd;
    if (format > 1) throw new Error('MIDI type 2 (independent sequences) is not supported; export as type 0 or 1.');
    if (nTracks < 1 || nTracks > MAX_TRACKS || (format===0 && nTracks!==1)) throw new Error('Unsupported MIDI track count.');
    if (division & 0x8000) throw new Error('SMPTE-based MIDI timing is not supported; export a PPQ-based MIDI file.');
    if (division < 1) throw new Error('Invalid MIDI ticks-per-quarter-note.');
    const ppq=division, notes=[], tempo=[], tracks=[], warnings=[];
    let totalTicks=0, hasSustain=false;
    for(let trackIndex=0;trackIndex<nTracks;trackIndex++){
      if (chunkId()!=='MTrk') throw new Error('Invalid MIDI: expected an MTrk chunk.');
      const length=u32(), end=cursor+length;
      if (end>data.length) throw new Error('Truncated MIDI track.');
      let tick=0, running=0, order=0, trackName=`Track ${trackIndex+1}`;
      const open = new Map(), presentChannels=new Set();
      while(cursor<end){
        tick+=vlq(end); order++;
        let status=byte(end), first=null;
        if(status<0x80){ if(running<0x80||running>=0xf0) throw new Error('Invalid running-status MIDI event.'); first=status; status=running; }
        else if(status>=0x80&&status<0xf0) running=status;
        else running=0;
        if(status===0xff){
          const kind=byte(end), n=vlq(end); need(n,end); const bytes=data.subarray(cursor,cursor+n);cursor+=n;
          if(kind===0x03) trackName=decode(bytes)||trackName;
          if(kind===0x51){if(n!==3)throw new Error('Invalid MIDI tempo event.');const mpqn=(bytes[0]<<16)|(bytes[1]<<8)|bytes[2];if(mpqn===0)throw new Error('Invalid zero MIDI tempo.');tempo.push({tick,mpqn,track:trackIndex,order});}
          if(kind===0x2f) { totalTicks=Math.max(totalTicks,tick);cursor=end;break; }
          continue;
        }
        if(status===0xf0||status===0xf7){const n=vlq(end);need(n,end);cursor+=n;continue;}
        if(status<0x80||status>=0xf0)throw new Error('Unexpected MIDI status byte.');
        const cmd=status&0xf0,ch=status&0x0f, key=first===null?byte(end):first;
        if(key>127)throw new Error('Invalid MIDI event data byte.');
        const oneData=cmd===0xc0||cmd===0xd0;
        const val=oneData?null:byte(end);
        if(val!==null&&val>127)throw new Error('Invalid MIDI event data byte.');
        if(cmd===0x90||cmd===0x80){
          presentChannels.add(ch);
          const k=ch+':'+key;
          if(cmd===0x90&&val>0){
            const note={track:trackIndex,channel:ch,pitch:key,velocity:val,onsetTick:tick,releaseTick:null};
            notes.push(note);
            if(notes.length>MAX_NOTES)throw new Error('Too many MIDI notes (limit 30,000).');
            if(!open.has(k))open.set(k,[]);
            open.get(k).push(note);
          }else{
            const active=open.get(k);
            if(active&&active.length)active.shift().releaseTick=tick;
          }
        }else if(cmd===0xb0&&key===64){hasSustain=true;}
      }
      cursor=end;
      totalTicks=Math.max(totalTicks,tick);
      for(const queue of open.values())for(const note of queue){note.releaseTick=tick;warnings.push('A note-on without a matching note-off was closed at track end.');}
      tracks.push({index:trackIndex,name:trackName,channels:Array.from(presentChannels).sort((a,b)=>a-b)});
    }
    if(notes.length===0)throw new Error('This MIDI file contains no note-on events.');
    // Build a canonical tempo map: an implicit 120 BPM at tick zero, with same-tick changes overwriting it.
    // In SMF1 the first track normally holds tempo; track/order are deterministic tie-breakers.
    tempo.sort((a,b)=>a.tick-b.tick||a.track-b.track||a.order-b.order);
    const tempoMap=[{tick:0,mpqn:DEFAULT_MPQN,ms:0}];
    for(const event of tempo){
      const last=tempoMap[tempoMap.length-1];
      if(event.tick===last.tick){last.mpqn=event.mpqn;continue;}
      const ms=last.ms+(event.tick-last.tick)*last.mpqn/ppq/1000;
      tempoMap.push({tick:event.tick,mpqn:event.mpqn,ms});
    }
    function tickToMs(tick){
      let lo=0,hi=tempoMap.length-1;
      while(lo<hi){const mid=Math.ceil((lo+hi)/2);if(tempoMap[mid].tick<=tick)lo=mid;else hi=mid-1;}
      const item=tempoMap[lo];return item.ms+(tick-item.tick)*item.mpqn/ppq/1000;
    }
    for(let i=0;i<notes.length;i++){
      const note=notes[i]; note.id=i;
      note.releaseTick=Math.max(note.onsetTick,note.releaseTick===null?totalTicks:note.releaseTick);
      note.onsetMs=tickToMs(note.onsetTick);
      note.releaseMs=tickToMs(note.releaseTick);
    }
    notes.sort((a,b)=>a.onsetMs-b.onsetMs||a.track-b.track||a.channel-b.channel||a.pitch-b.pitch||a.id-b.id);
    const groups=[];
    for(const track of tracks){
      for(const channel of track.channels){const count=notes.reduce((n,x)=>n+(x.track===track.index&&x.channel===channel?1:0),0);
        if(count)groups.push({id:`${track.index}:${channel}`,track:track.index,channel,name:`${track.name} · ch ${channel+1}`,count});
      }
    }
    const durationMs=Math.max(tickToMs(totalTicks),...notes.map(n=>n.releaseMs));
    if(hasSustain)warnings.push('Damper-pedal MIDI CC64 messages are not simulated; displayed duration follows note-off events.');
    if(durationMs>60*60*1000)warnings.push('This file exceeds an hour; playback and visualization may be slow.');
    return {format,ppq,tracks,groups,notes,tempoMap,durationMs,totalTicks,warnings:Array.from(new Set(warnings)),tickToMs};
  }
  return {parse};
});
