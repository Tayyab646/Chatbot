KRR Laptop Recommendation Chatbot
Problem Statement
Choosing a suitable laptop is difficult for many users because laptop specifications are technical and there are many options available in the market. A user may know their budget and general purpose, such as studying, programming, gaming, business work, or AI/ML, but may not know how to compare processors, RAM, storage, GPU type, battery life, display size, and portability.
Traditional recommendation systems often provide simple filtering based only on price or brand. These systems usually do not explain why a laptop is recommended. For a Knowledge Representation and Reasoning project, the main problem is to build a system that can represent user requirements and laptop specifications as knowledge, apply reasoning rules, and produce explainable laptop recommendations.
Proposed Solution
The proposed solution is a Laptop Recommendation Chatbot that asks the user a series of questions and recommends the most suitable laptop using a combination of vector retrieval and rule-based reasoning.
The system collects user answers as facts, retrieves relevant laptop records from ChromaDB, and then applies forward-chaining IF-THEN rules to rank the laptops. The final recommendation is based on reasoning, not random selection or simple manual filtering.
The solution has two major parts:
Retrieval: ChromaDB searches laptop descriptions and retrieves relevant laptop records.
Reasoning: A KRR reasoning engine applies rules to score and rank the retrieved laptops.
This makes the recommendation process explainable because the system shows which rules were satisfied and which rules were not satisfied.
About the Project
The KRR Laptop Recommendation Chatbot is an interactive web application developed for a Knowledge Representation and Reasoning subject. The project recommends laptops based on the user's purpose, budget, RAM requirement, GPU requirement, battery preference, weight preference, brand preference, and screen-size preference.
The chatbot asks questions one by one and stores the answers as user facts. Laptop data is stored in a CSV file and converted into searchable records inside ChromaDB. After collecting all user facts, the system builds a natural language query, retrieves relevant laptops, and applies reasoning rules to generate a final recommendation.
The project demonstrates how symbolic AI techniques and modern retrieval techniques can be combined in a practical recommendation system.
Objectives
Build an interactive laptop recommendation chatbot.
Represent user preferences as structured facts.
Represent laptop specifications as knowledge facts.
Use ChromaDB for retrieval of relevant laptop records.
Apply KRR rules for explainable decision-making.
Rank laptops using forward-chaining rule-based reasoning.
Provide explanations for the final recommendation.
Tech Stack
Technology	Use in Project
Python	Main programming language used to build the application logic
Streamlit	Used to create the web-based chatbot interface
Pandas	Used to load, clean, and validate the laptop CSV dataset
ChromaDB	Used as a vector database for similarity-based laptop retrieval
CSV Dataset	Used to store laptop records, specifications, descriptions, strengths, and limitations
Local Hash Embedding	Used to convert text descriptions into numeric vectors for ChromaDB
VS Code	Used as the development environment

Tools Used
Visual Studio Code: Code editor used for project development.
Python Virtual Environment: Used to manage project dependencies separately.
Streamlit: Used to create the user interface and chatbot flow.
ChromaDB: Used to store and search vector representations of laptop descriptions.
Pandas: Used for dataset loading and preprocessing.
GitHub README Markdown: Used for project documentation.
Techniques Used
Knowledge Representation
The system represents user requirements and laptop details as structured facts.
Example user facts:
purpose = Programming
budget = 200000
ram_required = 16GB
gpu_required = No
battery_preference = Medium
Example laptop facts:
brand = Lenovo
ram_gb = 16
storage_gb = 512
gpu_type = integrated
price_pkr = 155000
battery_life = good
Forward Chaining
The reasoning engine uses forward chaining. It starts from known facts and applies IF-THEN rules to infer which laptop is most suitable. Each laptop receives a score according to how many rules it satisfies.
Example rule:
IF user purpose is Programming
AND laptop RAM >= 16GB
AND laptop storage >= 512GB
THEN increase laptop score
Rule-Based Reasoning
The project uses manually defined rules for:
Budget
RAM
GPU
Purpose
Battery life
Weight
Brand
Screen size
These rules make the recommendation explainable because the system can show why a laptop was selected.
Vector Retrieval
ChromaDB performs similarity search. Laptop descriptions are stored as vectors. The user's final query is also converted into a vector. ChromaDB compares the query vector with laptop vectors and returns the most relevant records.
Local Hash Embedding
A lightweight local embedding function is used instead of a heavy transformer model. The embedding function converts text into a 384-dimensional vector using word hashing. This makes the system faster and easier to run on a normal laptop.
Use of ChromaDB
ChromaDB is used as a vector database. Its role is to retrieve relevant laptop records before reasoning is applied.
The process is:
Laptop descriptions from the CSV dataset are converted into vectors.
These vectors are stored in ChromaDB.
User answers are converted into a natural language query.
The query is converted into a vector.
ChromaDB returns laptops with similar vectors.
The reasoning engine ranks the retrieved laptops.
ChromaDB does not make the final decision. It only retrieves relevant candidates. The final decision is made by the KRR reasoning engine.
Embedding Technique
The project uses a custom local embedding function named:
HashEmbeddingFunction
This function is present in:
src/chroma_manager.py
It works by:
Splitting text into words.
Hashing each word.
Placing hashed values into a fixed-size vector.
Normalizing the vector.
Passing the vector to ChromaDB for storage or search.
This approach is lightweight and does not require large machine-learning libraries. The purpose of this embedding function is to allow ChromaDB to perform similarity search locally and reliably.
KRR Reasoning Rules
The reasoning engine applies rules such as:
If the laptop price is within the user's budget, increase the score.
If the laptop RAM meets the required RAM, increase the score.
If the user needs gaming or AI/ML, prefer a dedicated GPU.
If the user needs programming, prefer at least 16GB RAM and 512GB SSD.
If the user prefers high battery life, prefer laptops with good or excellent battery.
If the user prefers lightweight laptops, prefer laptops marked as light.
If the user has a brand preference, increase the score for matching brands.
If the screen size matches the user's preference, increase the score.
After applying all rules, laptops are sorted by score. The laptop with the highest score becomes the best recommendation.
System Architecture
The system architecture can be described in the following steps:
The user interacts with the Streamlit chatbot.
The chatbot collects answers and stores them as facts.
The CSV dataset provides laptop knowledge.
Laptop descriptions are stored in ChromaDB as vectors.
A query is generated from user facts.
ChromaDB retrieves relevant laptops.
The reasoning engine applies KRR rules.
The final recommendation and alternatives are displayed.
Main Modules
Module	Purpose
app.py	Main Streamlit application and chatbot interface
data_loader.py	Loads and validates the CSV dataset
chroma_manager.py	Manages ChromaDB, embeddings, storage, and retrieval
reasoning_engine.py	Applies KRR rules and ranks laptops
query_builder.py	Converts user facts into a search query
utils.py	Contains helper functions for formatting and normalization

Expected Output
The system produces:
Collected user facts
A generated retrieval query
Best laptop recommendation
Recommendation score
Laptop specifications
Strengths and limitations
Rules satisfied
Rules not satisfied
Top alternative laptops
Why This Project Fits KRR
This project fits the Knowledge Representation and Reasoning domain because it uses facts, rules, and inference. User answers and laptop specifications are represented as knowledge. The reasoning engine applies rules to infer the most suitable laptop. The result is explainable because the system shows the reasoning behind the recommendation.
Limitations
The dataset contains a limited number of laptop records.
The hash-based embedding method is lightweight but less powerful than transformer embeddings.
Rule weights are manually assigned.
Recommendation quality depends on the accuracy of the CSV dataset.
Future Enhancements
Add a larger laptop dataset.
Add more detailed rules for processors, GPU performance, and battery hours.
Add comparison charts for recommended laptops.
Add an admin panel to insert new laptop records.
Improve embedding quality using transformer models if enough system resources are available.
Allow users to adjust the importance of budget, performance, portability, and brand.
Conclusion
The KRR Laptop Recommendation Chatbot is an explainable recommendation system that combines Streamlit, ChromaDB, local embeddings, and rule-based reasoning. It demonstrates how user requirements and laptop specifications can be represented as facts and processed through KRR techniques to generate meaningful recommendations.
