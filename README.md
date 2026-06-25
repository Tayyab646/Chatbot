# KRR Laptop Recommendation Chatbot
## Problem Statement
Choosing a suitable laptop is difficult for many users because laptop specifications are technical and there are many options available in the market. A user may know their budget and general purpose, such as studying, programming, gaming, business work, or AI/ML, but may not know how to compare processors, RAM, storage, GPU type, battery life, display size, and portability.
Traditional recommendation systems often provide simple filtering based only on price or brand. These systems usually do not explain why a laptop is recommended. For a Knowledge Representation and Reasoning project, the main problem is to build a system that can represent user requirements and laptop specifications as knowledge, apply reasoning rules, and produce explainable laptop recommendations.
## Proposed Solution
The proposed solution is a **Laptop Recommendation Chatbot** that asks the user a series of questions and recommends the most suitable laptop using a combination of vector retrieval and rule-based reasoning.
The system collects user answers as facts, retrieves relevant laptop records from ChromaDB, and then applies forward-chaining IF-THEN rules to rank the laptops. The final recommendation is based on reasoning, not random selection or simple manual filtering.
The solution has two major parts:
- **Retrieval:** ChromaDB searches laptop descriptions and retrieves relevant laptop records.
- **Reasoning:** A KRR reasoning engine applies rules to score and rank the retrieved laptops.
This makes the recommendation process explainable because the system shows which rules were satisfied and which rules were not satisfied.
## About the Project
The **KRR Laptop Recommendation Chatbot** is an interactive web application developed for a Knowledge Representation and Reasoning subject. The project recommends laptops based on the user's purpose, budget, RAM requirement, GPU requirement, battery preference, weight preference, brand preference, and screen-size preference.
The chatbot asks questions one by one and stores the answers as user facts. Laptop data is stored in a CSV file and converted into searchable records inside ChromaDB. After collecting all user facts, the system builds a natural language query, retrieves relevant laptops, and applies reasoning rules to generate a final recommendation.
The project demonstrates how symbolic AI techniques and modern retrieval techniques can be combined in a practical recommendation system.
## Objectives
- Build an interactive laptop recommendation chatbot.
- Represent user preferences as structured facts.
- Represent laptop specifications as knowledge facts.
- Use ChromaDB for retrieval of relevant laptop records.
- Apply KRR rules for explainable decision-making.
- Rank laptops using forward-chaining rule-based reasoning.
- Provide explanations for the final recommendation.
## Tech Stack
| Technology | Use in Project |
|---|---|
| Python | Main programming language used to build the application logic |
| Streamlit | Used to create the web-based chatbot interface |
| Pandas | Used to load, clean, and validate the laptop CSV dataset |
| ChromaDB | Used as a vector database for similarity-based laptop retrieval |
| CSV Dataset | Used to store laptop records, specifications, descriptions, strengths, and limitations |
| Local Hash Embedding | Used to convert text descriptions into numeric vectors for ChromaDB |
| VS Code | Used as the development environment |
## Tools Used
- **Visual Studio Code:** Code editor used for project development.
- **Python Virtual Environment:** Used to manage project dependencies separately.
- **Streamlit:** Used to create the user interface and chatbot flow.
- **ChromaDB:** Used to store and search vector representations of laptop descriptions.
- **Pandas:** Used for dataset loading and preprocessing.
- **GitHub README Markdown:** Used for project documentation.
## Techniques Used
### Knowledge Representation
The system represents user requirements and laptop details as structured facts.
Example user facts:
```text
purpose = Programming
budget = 200000
ram_required = 16GB
gpu_required = No
battery_preference = Medium
```
Example laptop facts:
```text
brand = Lenovo
ram_gb = 16
storage_gb = 512
gpu_type = integrated
price_pkr = 155000
battery_life = good
```
### Forward Chaining
The reasoning engine uses forward chaining. It starts from known facts and applies IF-THEN rules to infer which laptop is most suitable. Each laptop receives a score according to how many rules it satisfies.
Example rule:
```text
IF user purpose is Programming
AND laptop RAM >= 16GB
AND laptop storage >= 512GB
THEN increase laptop score
```
