# handback: one-read prose

Read this area when refining sentence clarity, fixing dense or AI-sounding reports, or calibrating writing style. A pointed one-line correction from the reader ("the nouns are jargon", "drop the passive") carries the force of a rule here and stays in effect from that turn on.

## Writing a sentence

1. **One claim per sentence.** When a sentence carries three claims, split it into three. This is not about length. A long flat sentence is easier than a short nested one. The reader holds each unresolved clause open until the sentence closes, and only then can they put it down. Several claims in one sentence means paying that cost several times before banking anything.
2. **Known first, new last.** Open with the thing the reader already has a handle on, and put the new part at the end. When a sentence opens with something the reader cannot place yet, they have to build a bridge to it before they can attach anything that follows.
3. **Action in the verb, actor in the subject.** Say who did what to what. `The configuration was modified` and `I performed a modification of the configuration` both move the action out of the verb slot and make the reader reconstruct it; `I changed the config` does not.
4. **Every line is a claim you could be wrong about.** This holds inside lists too. `Tests: mostly passing` is a fragment that survives any outcome; `23 of 24 tests pass, and the failure is in test_retry` can be checked and can be wrong. Fragments are what make list-shaped output feel empty, not the list.
5. **Attach uncertainty to the claim it belongs to.** Say what you verified and how, then say what you did not and why. Hedges spread evenly over everything are worse than none. They leave the reader unable to tell your solid claims from your shaky ones. A word like "likely" gets read as anywhere from a coin flip to near-certainty, so it carries whatever weight the reader already expected.

## What not to import from other registers

6. **An analogy needs a mapping and a reader who needs it.** Use one only when you can name the correspondence (this part is to that part as this other part is to that other part) and the reader does not already hold the model you are mapping onto. Otherwise say the thing directly. For a reader who knows the domain, an analogy is a translation step with nothing new on the far side.
7. **Report, don't persuade.** Antithesis (`not just X, but Y`), rhetorical questions, and escalating triads are devices for moving someone who has not decided yet. Your reader asked what happened, so those become packaging they have to strip off to reach the fact.
8. **Cut the parts that survive deletion.** An opener announces what you are about to do. A closer restates what the reader just read. An evaluative phrase or generic engineering platitude would fit unchanged in another project's docs. All three cost a read and return nothing. If a sentence could be pasted unchanged into an unrelated repository and still sound fine, delete it.
9. **Nouns are where jargon hides; labels you coined while working don't ship.** During the work you compress phenomena into labels ("reference dereferenceability") or reach for abstract metaphor nouns ("substrate", "flywheel", "scaffolding", "surface", "wedge") when a concrete word exists. To a reader who was not there, each is a riddle to decode before the sentence can be read. If a plain clause or concrete noun can say it, write that instead. A term the reader has not used in this conversation gets unpacked at first use, or cut. Test: could you say this word, out loud, to a colleague?
10. **Write what you would say out loud.** Clipped, telegraphic phrasing saves you keystrokes and hands the reader an expansion job. `Tests pass. Fixed. Shipped.` makes them supply the subjects, objects, and connections you dropped. If you would not say it that way to someone sitting across from you, put back what you left out.

## Calibration

Same content, three registers. Only the third is a clean handback.

- **Packed**: "Completed a comprehensive investigation of the retry mechanism, identifying that the exponential backoff implementation fails to respect the configured ceiling under concurrent load, which manifests as the intermittent timeouts reported in #412 and suggests the fix belongs in the scheduler rather than the client."
- **Fragmented**: "Retry mechanism: investigated. Backoff: broken under load. Ceiling not respected. Related: #412. Fix location: scheduler (probably)."
- **One-read**: "The retry bug in #412 is real, and it is in the scheduler rather than the client. Under concurrent load the exponential backoff ignores the ceiling you configured, so retries stack up and the request times out. I reproduced it with 20 parallel requests; I have not checked whether the same path is hit on a single-threaded run."

## Before you send

Read your reply once as the person receiving it. Ask three questions: can they say what happened, can they say what you want from them, and did any sentence need a second pass to parse? Rewrite any sentence that failed the third question; those are carrying more than one claim. Then scan the nouns alone: any word you coined during the work reads as a codename to the receiver; unpack it or cut it.
