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
  

## ADDING IN KNOT TYING GUIDES FOR FISHING KNOTS
- The app should include a section for knot tying guides, allowing users to learn and reference various fishing knots [as-many-as-we-can-find-step-by-step-images-for]. This section should include step-by-step instructions, diagrams/images for tying different types of knots used in fishing. I should be able to search for specific knots and save my favorite ones for quick access.
  - The knot tying guides should also include tips and best practices for tying knots effectively, as well as information on which knots are best suited for different fishing scenarios and types of fish.
  - We will need to download images from online, they must be step by step images for guidence of tying the knots.
  - It needs the ability to potentially add in animated assets from another app if I get permission, **NOTE**: I have emailed the *"Knots 3D"* creator for permission. In the mean time just have the knot tying guides link to each of the knots in the *"Knots 3D"* app.


## ADDITONAL FEATURES
- [x] **Weather Integration**: The app should provide real-time weather updates and forecasts for the user's current location, helping them plan their fishing trips more effectively. This feature can include information on temperature, wind speed, precipitation, and other relevant weather conditions that may affect fishing.
- [x] **Regulations and Licensing**: The app should include information on local fishing regulations and licensing requirements for the user's location. This feature can help users stay compliant with local laws and avoid fines or penalties while fishing.
- [x] **Analytics and Insights**: The app can include analytics features that provide users with insights into their fishing habits, such as the types of lures used, success rates for different techniques, and patterns in their fishing trips. This information can help users make informed decisions and improve their fishing strategies over time.
- **Integration with External APIs**: The app can integrate with external APIs to provide additional functionality and data sources. This can include APIs for weather data, fishing reports, mapping services, and other relevant information that can enhance the user's fishing experience.
- **Integration with Mapping and Navigation Services**: The app can integrate with mapping and navigation services to provide users with directions to fishing spots, access to maps of local waterways, and information on nearby amenities such as bait shops and boat ramps. This feature can enhance the user's fishing experience by providing valuable location-based information.


## FIXING AND ADDING NEW FEATURES
Two thing I want to fix something and add a  new feature. to the fishing app.

- First, under the library button on the home screen and then under concept notes. Some of these notes use the mermaid diagramming syntax to create visual representations of concepts. I want to add a feature that allows users to view these mermaid diagrams directly within the app, rendering them as interactive diagrams that can be zoomed in and out, and potentially edited or annotated by the user.
- Second, I would like to have a button somewere, possibly on each of the water-ways home page, that allows me top take a pictures of the waterway and save thenm to that waterway as visual reference for later use. This feature can enhance the user's fishing experience by providing a visual record of the waterway, allowing them to track changes over time and reference specific locations for future fishing trips. It could also be cool to use a vision model to analyze the photo and provide information about the waterway, such as identifying fish species present, water conditions, and any potential hazards or points of interest. This feature can enhance the user's fishing experience by providing valuable insights based on visual data captured in real-time. But im not sure how well that could work.
