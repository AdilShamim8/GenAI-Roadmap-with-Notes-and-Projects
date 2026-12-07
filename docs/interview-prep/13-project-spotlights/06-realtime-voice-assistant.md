# Project 06 Spotlight: Realtime Voice Assistant

> How to present project 06 in interviews. Source: [`projects/06-realtime-voice-assistant/`](../../../projects/06-realtime-voice-assistant/README.md) — 4 tests, browser mic -> WebSocket -> OpenAI Realtime API -> audio out + tool calls.

## The 30-second pitch

"A sub-second voice assistant in the browser: mic streams over WebSocket to the Realtime API, audio streams back, and barge-in — the user interrupting the agent — actually works. Speech-to-speech, not ASR-then-LLM-then-TTS, which is why the latency budget closes: no pipeline to serialize. The hard 20% is turn-taking: server-side VAD with a patient silence threshold, and on speech-started I cancel in-flight generation in under a frame — a model that talks over the user once reads as broken forever. 4 offline tests."

## Why this project signals well

Voice is the highest-latency-sensitivity surface in GenAI, and this project shows you've internalized that *perceived* latency ≈ time-to-first-audio, and that conversational UX lives or dies on interruption handling. It also proves you understand why speech-to-speech is an *architecture*, not a convenience.

## The architecture you must be able to draw

Browser mic (getUserMedia) -> WebSocket -> OpenAI Realtime API session (model `gpt-realtime-2.1`) -> `session.update` (server VAD: threshold 0.5, silence 500ms, voice, modalities) -> `input_audio_buffer.append` both ways -> `response.audio.delta` to speaker; on `input_audio_buffer.speech_started`: `response.cancel` + stop playback. Tool calls round-trip inside the session.

## The three hardest follow-ups

1. **"Why not ASR -> LLM -> TTS? It's more debuggable."** — It is more debuggable — and its serial latency (ASR + LLM TTFT + TTS) blows a sub-second budget, and prosody/interruption context dies at each handoff. Speech-to-speech keeps turn-taking in the model. The honest trade: harder to instrument (transcript events as the system of record), so log events, not audio pipelines (`11-realtime-voice/01-openai-realtime-api.md`).
2. **"Your VAD cuts off slow speakers. What do you tune, and what does it cost?"** — `silence_duration_ms` up (patience); the cost is every turn feels slower for everyone. The expert move: keep energy VAD patient, add the *semantic* signal — act fast only after clear end-of-turn markers (declarative + falling prosody). The asymmetry: cutting off a mid-thought user feels broken immediately; 300ms extra patience feels like thinking (`11-realtime-voice/03-vad-and-interruption.md`).
3. **"Audio goes through your server. Now what?"** — Egress and data handling: audio is PII-adjacent (voiceprints), so retention policy, redaction of transcript-side PII, region pinning, and consent flow. Mentioning this unprompted is a senior signal — voice systems get security reviews that text systems skip.

## Numbers to know cold

4 tests. The VAD defaults you shipped (threshold 0.5, silence 500ms) and why. The barge-in cancel budget (~100ms or it reads as "didn't hear me"). Realtime audio pricing per 1M input/output (from `LAST_VERIFIED.md`) if asked about cost.

## The failure story to have ready

"Echo: the user's speaker output re-triggered VAD through their mic — the agent interrupted *itself*. Fix: browser-side echo cancellation constraint in getUserMedia, plus a local flag suppressing VAD while response audio plays. Voice bugs are physical, not just algorithmic — test on a laptop speaker, not headphones."

## What NOT to say

- "Latency is the model's problem" — TTFT and first-audio are your architecture's problem: session config, VAD tuning, and network path all move it.
- "We'll add interruption later" — barge-in is not a feature; it's table stakes, and retrofitting it rewrites your event loop.
