# AI voice agent cost worksheet

Article: https://www.best-ai-agents.io/ai-voice-agent-cost-per-minute/
Rates checked: 2 Jan 2027. Recheck vendor pricing before budgeting; plan, model, voice, telephony route and concurrency change the result.

## All-in minute

```text
all-in cost per minute =
  platform
+ transcription (speech-to-text)
+ model (LLM)
+ voice (text-to-speech)
+ telephony
```

Monthly cost = (all-in cost per minute x billed minutes) + fixed monthly fees + numbers/concurrency + taxes/fees.

## Rates checked 2 Jan 2027

| Platform | Headline / platform rate | All-in example from article | Notes |
|---|---:|---:|---|
| Vapi | $0.05/min hosting | $0.082-$0.129/min before telephony; about $0.090-$0.137/min with Twilio at $0.008/min | Add transcription, model, voice and telephony |
| Retell AI | $0.055/min infrastructure | About $0.120/min cheap stack; about $0.149/min premium stack | Add transcription, model, voice and telephony |
| Bland AI | Start $0.14/min; Build $0.12/min | $0.14/min Start with no monthly fee; $0.12/min Build plus $299/month | Confirm what is included on the chosen plan |

## Your inputs

| Input | Value |
|---|---:|
| Platform $/min |  |
| Transcription $/min |  |
| Model $/min |  |
| Voice $/min |  |
| Telephony $/min |  |
| **All-in $/min** |  |
| Billed minutes/month |  |
| Fixed monthly fees $ |  |
| **Monthly total $** |  |

## Break-even

```text
break-even minutes per month =
  fixed monthly fees / (value or avoided cost per minute - all-in cost per minute)
```

Break-even calls = break-even minutes / average billed minutes per call.

If value or avoided cost per minute is less than or equal to the all-in cost per minute, there is no break-even on cost alone. Compare against the fully loaded human alternative, and include failed calls, retries, transfers, supervision and quality review.
