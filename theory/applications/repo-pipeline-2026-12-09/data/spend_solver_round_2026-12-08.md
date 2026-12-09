*Copy of the box record /workspace/gtao-build/solver/SPEND.md (8 Dec 2026), for the pipeline note; unchanged.*

# Spend log, solver/scaling build (8 Dec 2026, times ET)

Credits are read with the bot's subscription-usage report ("Additional usage credits left"). The same report shows a weekly included limit (shared with other apps); runs may draw on included usage before credits, so a credit delta can understate a run's cost.

| run | model | start (ET) | credits before | weekly used before | end (ET) | credits after | weekly used after | note |
|---|---|---|---|---|---|---|---|---|
| astra1 scaling | gpt-6.2-astra xhigh | 09:25 | $58.15 | 41.8% | | | | one scoped run, prompt astra1/PROMPT.md |
| astra1 scaling (done) | gpt-6.2-astra xhigh | 09:25 | $58.15 | 41.8% | 09:44 | $53.11 | 42.3% | 28 turns, 18.6 min; tokens: 4.01M cache read, 196k cache write, 36.8k output, 10.5k reasoning. The $5.04 credit drop also covers this executor's own usage over the same 22 min, so it is an upper bound on the run. |
| revA + revB (1st) reviews | grok-4.7 xhigh | 09:48 | $53.11 | 42.3% | 10:36 | $53.11 | 42.9% | revA PASS (19 turns, 26.6 min; 2.0M cache read, 315k input, 87k output). revB's first run died with no output (process gone, no exit line, empty json) after ~40 min; relaunched detached at 10:35. Credits unchanged: both drew on included weekly usage (+0.6 points, shared with this executor). |
| revB (2nd run) | grok-4.7 xhigh | 10:35 | $53.11 | 42.9% | 11:15 | $53.11 | 43.3% | hit the 40 min timeout (EXIT 124) with no findings; REVIEW_B.md stayed 'in progress'. Not relaunched. Credits left $53.11 at 11:15 ET. |
| astra2 critique + large-system method | gpt-6.2-astra xhigh | 11:17 | $53.11 | 43.4% | | | | detached (setsid nohup, EXIT file), fresh clone at 3034491f, prompt astra2/PROMPT.md; authorized by Chad pt3157u |
| astra2 (done) | | 11:17 | $53.11 | 43.4% | 11:37 | $47.67 | 44.0% | 36 turns, 19.9 min; 4.80M cache read, 183k cache write, 42.0k output, 14.8k reasoning. $5.44 drop includes this executor's concurrent usage (upper bound). |
| astra2b follow-up (fork of session 24c6eade, selection and modules) | gpt-6.2-astra xhigh | 11:43 | $47.67 | 44.0% | | | | per parent steering 11:20; detached, EXIT2 file |
| astra2b (done) | gpt-6.2-astra xhigh | 11:42 | $47.67 | 44.0% | 11:49 | $47.67 | 44.3% | 14 turns, 7.0 min; 3.04M cache read, 52.7k cache write, 15.9k output, 8.2k reasoning. Credits unchanged: drew on included weekly usage. |
| revC (#359 fix re-review), revD (design-large NOTE+code), revE (SELECTION_MODULES) | grok-4.7 high | 11:41 / 11:45 / 11:58 | $47.67 | 44.3% | | | | detached, narrow scope |
| revC / revD / revE (done) | grok-4.7 high | 11:41-11:58 | $47.67 | 44.3% | 12:15 | $47.67 | 44.6% | revC PASS (2 MINOR, applied at 92a34944); revE PASS (no findings, EXIT 0 ~12:10); revD PASS (2 MINOR, applied at caf11bc7; EXIT 0 ~12:15). Credits unchanged: included weekly usage. |
