# Isolate the first divergence

Create a timeline from observation back to the last agreed state. Match configuration, inputs, environment and measurement system. Preserve contrary examples. If clocks disagree, use a shared event ID and ordering evidence.

| Candidate | Predicted observation | Discriminator |
|---|---|---|
| Input or operator variation | Same pattern follows input across builds | Replay matched good and bad inputs |
| Configuration change | Pattern follows version or lot | Compare known good with changed factor under matched conditions |
| Interaction | Only joint change reproduces | Compare neither, each alone and both |
| Measurement error | Independent reading disagrees | Check reference sample and instrument |

For an intermittent symptom, log opportunities as well as failures, define an observation window and preserve the event immediately preceding failure. A short clean run leaves recurrence risk open. Where safe, restore the suspect condition in isolation and check whether the failure returns. If reproduction would create harm, use retained evidence or a safe surrogate and limit the claim. Record open hypotheses instead of forcing one cause.
