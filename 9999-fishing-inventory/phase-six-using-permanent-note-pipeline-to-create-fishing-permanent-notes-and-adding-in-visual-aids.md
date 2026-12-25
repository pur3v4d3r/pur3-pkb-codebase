# PHASE SIX USING PERMANENT NOTE PIPELINE TO CREATE NEW FISHING PERMANENT NOPTES AND ADDING IN MORE VISUAL AIDS
## GOAL
- I have a project that Im currently working on, it is a *fishing inventory and guidence mini-vault* for use with my fishing. It has a collection of various lure, techniques, and guidence, etc. that has been created through using both **Claude Code** and **Local LLMs**.
- I have **pipeline** for **creating permanent notes** in the larger vault, I would like to use this to start creating *new* permanent notes on fishing. I can then give to as a list for other LLMS to create reports and reference notes that will automatically link to permanent notes in the mini-vault.
- I also have a prompt for creating basic visual diagrams, I would like to use this prompt as an example of the types of visual elements I want to add to the fishing inventory and guidence mini-vault notes that are already created [not-the-permanent-notes-we-are-going-to-create-as-i-believe-the-pipeline-takes-care-of-this].
- In addition to this I want to figure out a way of using local LLMs to not only to add in these basic visuals, but to add in dataview/charts/meta-bind to the collection of lure notes, technique, and guidence notes. **NOTE**: All three of these use special syntax, and as such **MUST** be checked before finishing.

## PERMANENT NOTES PIPELINE AND INFORMATION
### IMPORTANT LOCATIONS
- `D:\10_pur3v4d3r's-vault\99-scripts` -> Main scripting folder
  - `D:\10_pur3v4d3r's-vault\99-scripts\report-extraction-to-permanent-notes-building` -> v2
  - `D:\10_pur3v4d3r's-vault\99-scripts\report-extraction-to-permanent-notes-building-v3` -> v3
  - `D:\10_pur3v4d3r's-vault\99-scripts\report-extraction-to-permanent-notes-building-v4` -> v4
  - `D:\10_pur3v4d3r's-vault\99-scripts\report-extraction-to-permanent-notes-building-v5` -> v5
  - `D:\10_pur3v4d3r's-vault\99-scripts\report-extraction-to-permanent-notes-building-v6` -> most recent work done
  - `D:\10_pur3v4d3r's-vault\99-scripts\synthetic-permanent-note-seeds` -> creating permanent note seeds
- `D:\10_pur3v4d3r's-vault\9999-fishing-inventory` -> Mini-vault location
- `D:\01-projects\fishing-inventory` -> location outside of vault for storage of items not for git
- `D:\10_pur3v4d3r's-vault\999-report-organizing\_permanent-notes` -> Current permanent notes that have been created using the pipeline.
[use-these-as-exemplar-for-how-thhe-fishing-permanent-notes-should-be-as-in-depth-and-look-and-feel]
- `D:\10_pur3v4d3r's-vault\wiki-links.md` -> Example of the type of list I give to the LLMs to generate reports using wiki-links from my permanent notes.
- `D:\10_pur3v4d3r's-vault\.github\agents` -> A bunch of various **prompts** that can be used in the phase of the project.
#### NOTES
- There are 3 reports that we can use to start with, as they have wiki-links with no permanent notes built yet.
- You need to review the pipeline [to-get-a-good-handle-on-the-work-thats-been-done-and-how-it-works] then using the various pipeline assests extract the wiki-links that will get permanent notes from the reports/reference-notes here -> `D:\10_pur3v4d3r's-vault\9999-fishing-inventory\reports-and-reference-notes-by-gemeini-neon-high-thinking`. This is the starting permanent notes we need to create.
- You also need to create a list of as many different permanent note names to use [making-sure-to-use-the-exact-naming-convention-found-in-the-larger-vaults-permanent-notes-so-they-will-populate-correctly], that are along the topic of fishing, northeastern florida fishing, largemouth bass, etc. [the-reports-im-showing-you-can-give-you-example-themes-you-can-use-to-do-this].
- You will need to take this list of permanent note names as well as the names extracted from the already generated reports/reference and create the permanent note seed JSONs that the local LLMs will use to build the permanent notes.
- After this begin the pipeline to create the permanent notes from the permanent note seeds you have created.

## NOTE VISUALS
### IMPORTANT LOCATIONS
- `D:\10_pur3v4d3r's-vault\.github\agents\report-visual-aids-agent.md` -> prompt with the types of visuals to introduce

### NOTES
- The permanent notes already created use these visual aid so they should be in the new permanent notes we will create, however the rest of the lure notes, guidence, and technique notes will need the same visual aids. You can use this prompt as an exemplar of how to best do so.


### DECISIONS
D1 -> 
  - cited claims first
  - then the Gemini reports
  - then fresh web research
D2 -> Report tlinks and about 150 new terms
D3 -> Best models for the job I have a 4090 so no problem using models
D4 -> Both if its feasable
D5 -> Full but run in batches



## Getting QUICKADD LLM FEATURES ON SURFACE PRO
While we are waitng, I have a **Surface Pro 9 or 10** I cant remember which one exactly. I want to be able to use the **Quickadd LLM features** there as well. As it has *no where near* the capabilites of this machine with the 4090, I need another two macro/scripts written for a model that can run locally on that machine. As well as the ability to re-create the embeddings, so an embedding model is needed as well. 
- I think the easiest way to accomplish this would be to have you write out a *session starter prompt* with **step by step guides** on how to create the  quickadd additions, download the appropriate models [embedding-and-chat], and then run the embedding model to create the proper embeddings on that machine [the-surface]. 
- It should instrcut the new session of Claude Code on **exactly what to do** to replicate the quickadd features and to accomplish getting everything working on the surface.
- Ill then upload the starter prompt to a new session of Claude Code running on the surface in VS code and it can handle everything.