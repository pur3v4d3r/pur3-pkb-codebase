Review the following information for planning and then creating a smartphone app for android. Then begin the planning and task decomp phase.

# CREATING A SMARTPHONE APP FROM FISHING MIN-VAULT
## GOAL
I have a project that Im working on, its a min-vault for Obsidian that is an inventory of my lures, guidence and techniques for fishing in and around Northeastern Florida. I want to create a smartphone app that allows me to access this information easily while I'm out fishing. The app should be user-friendly, allow for quick searches, and have the ability to add new entries on the go. I would like to potentially add in the ability to use a local LLM that runs on the smartphone for generating fishing tips and advice based on the user's location and the type of fish they are targeting. I would like to be able to ask the app questions like "What is the best lure for bass in this area?" or "What techniques work best for florida largemouth bass in the winter??" and the LLM use the information in the database from the mini-vault to answer the question, it can pull up my specific lures from the inventory and provide guidance based on my notes and techniques.

## FEATURES
- **Inventory Management**: Users can view, add, edit, and delete entries for lures, techniques, and guidance. -> Should have a camera feature to quickly add new lures by taking a photo, then the LLM vision model can analyze the photo and suggest a name, type, and other relevant details for the lure. It should also have a barcode scanner for soft plastics, so I can scan the barcode and the relevant ionformation is automatically added to the inventory.
- **Search Functionality**: Users can quickly search through their inventory using keywords, categories, or tags. The search should be optimized for speed and accuracy, allowing users to find the information they need without hassle.
- **Local LLM Integration**: The app should integrate a local language model that can provide personalized fishing tips and advice based on the user's location, target fish species, and the information stored in the inventory. The LLM should be able to answer questions like "What is the best lure for bass in this area?" or "What techniques work best for Florida largemouth bass in the winter?" using the user's specific inventory data.
- **Offline Functionality**: The app should work offline, allowing users to access their inventory and receive advice even when they don't have an internet connection. This is crucial for fishing trips in remote areas. Meaning the LLM should be able to run locally on the device without needing to connect to external servers.
- **User-Friendly Interface**: The app should have an intuitive and easy-to-navigate interface that allows users to quickly access their inventory, search for information, and receive advice. The design should be clean and visually appealing, with clear icons and labels for each feature.
- **Location-Based Recommendations**: The app should use the device's GPS to provide location-specific recommendations for fishing techniques, lures, and guidance. This feature can help users make informed decisions based on their current location and the local fishing conditions.

## NOTES
- This will be running on a smartphone, a Samsung Galaxy S23 Ultra, so the app should be optimized for Android devices and take advantage of the device's capabilities, such as the camera, GPS, and processing power.
- The app should be designed with scalability in mind, allowing for future updates and additional features as needed.
- The app should prioritize data security and privacy, ensuring that user information and inventory data are protected and not shared without consent.
- The app should include a backup and sync feature, allowing users to save their inventory data to pc and export it for safekeeping.
- The app should have a clean and intuitive design that makes it easy for users to navigate and find the information they need.
- I have a 4090 GPU and i91400k CPU, so the LLM can be trained and fine-tuned on my local machine before being deployed to the smartphone app. This will allow for a more personalized and accurate experience for the user.
  - We can also use local LLMs to create some of the app features if its trust worthy and worth it. For example, we can use a local LLM to generate code snippets for the app or to help with testing and debugging. This can save time and improve the overall quality of the app.
## KEY LOCATIONS
- `D:\10_pur3v4d3r's-vault\9999-fishing-inventory` -> The main mini-vault
- `D:\01-projects\fishing-inventory` -> Out of vault folder for most large data and things not for git
### PROMPTS THAT CAN BE USED
##### AGENTS THAT CAN BE USED
- `D:\10_pur3v4d3r's-vault\.claude\agents` -> Claude Specific Agents
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\clean-architecture-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\code-pairing-assistant.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\code-quality-guardian.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\code-review-master.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\context-manager.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\database-architect.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\dependency-manager.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\document-generation-master-prompt.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\environment-manager.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\expo-react-native-development-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\java-refactor-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\languages\java-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\languages\javascript-typescript-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\languages\python-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\kotlin-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\llm-finetuning-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\llmops-engineer.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\machine-learning-engineer.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\mcp-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\performance-optimization-specialist.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\performance-profiler.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\performance-testing-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\prompt-engineering-specialist.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\prompt-engineering-agent-v400-hybrid-totcot-202512271150-016.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\python-data-scientist.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\rag-architecture-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\release-manager.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\search-specialist.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\security-audit-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\security-specialist.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\session-manager.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\subagent-architect.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\team-configurator.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\terraform-infrastructure-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\test-automation-specialist.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\agents\test-strategy-architect.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\architecture\design-patterns-expert.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\architecture\microservices-architect.md`
  - `D:\10_pur3v4d3r's-vault\.claude\agents\data-science\machine-learning-engineer.md`
- `D:\10_pur3v4d3r's-vault\.github\agents` -> More general agents that can be used for various tasks
  - `D:\10_pur3v4d3r's-vault\.github\agents\_python-script-generator-expert-v1.0.0.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\_prompt-engineer-agent.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\application-building.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\comprehensive-reasoning-prompt-clean.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\documentation-specialist.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\fastapi-expert.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\nlp-llm-integration-expert.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\pkb-script-builder-agent.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\pkb-scripting-architect.md`
  - `D:\10_pur3v4d3r's-vault\.github\agents\prompt-multiple-agents-prompt-engineering-20260107025078.md`
  - `