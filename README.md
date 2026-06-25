\subsection{Vector Retrieval}

ChromaDB performs similarity search. Laptop descriptions are stored as vectors. The user's final query is also converted into a vector. ChromaDB compares the query vector with laptop vectors and returns the most relevant records.

\subsection{Local Hash Embedding}

A lightweight local embedding function is used instead of a heavy transformer model. The embedding function converts text into a 384-dimensional vector using word hashing. This makes the system faster and easier to run on a normal laptop.

\section{Use of ChromaDB}

ChromaDB is used as a vector database. Its role is to retrieve relevant laptop records before reasoning is applied.

The process is:

\begin{enumerate}
    \item Laptop descriptions from the CSV dataset are converted into vectors.
    \item These vectors are stored in ChromaDB.
    \item User answers are converted into a natural language query.
    \item The query is converted into a vector.
    \item ChromaDB returns laptops with similar vectors.
    \item The reasoning engine ranks the retrieved laptops.
\end{enumerate}

ChromaDB does not make the final decision. It only retrieves relevant candidates. The final decision is made by the KRR reasoning engine.

\section{Embedding Technique}

The project uses a custom local embedding function named:

\begin{lstlisting}
HashEmbeddingFunction
\end{lstlisting}

This function is present in:

\begin{lstlisting}
src/chroma_manager.py
\end{lstlisting}

It works by splitting text into words, hashing each word, placing the hashed values into a fixed-size vector, and normalizing the vector. This approach is lightweight and does not require large machine-learning libraries.

The purpose of this embedding function is to allow ChromaDB to perform similarity search locally and reliably.

\section{KRR Reasoning Rules}

The reasoning engine applies rules such as:

\begin{itemize}
    \item If the laptop price is within the user's budget, increase the score.
    \item If the laptop RAM meets the required RAM, increase the score.
    \item If the user needs gaming or AI/ML, prefer a dedicated GPU.
    \item If the user needs programming, prefer at least 16GB RAM and 512GB SSD.
    \item If the user prefers high battery life, prefer laptops with good or excellent battery.
    \item If the user prefers lightweight laptops, prefer laptops marked as light.
    \item If the user has a brand preference, increase the score for matching brands.
    \item If the screen size matches the user's preference, increase the score.
\end{itemize}

After applying all rules, laptops are sorted by score. The laptop with the highest score becomes the best recommendation.

\section{System Architecture}

The system architecture can be described in the following steps:

\begin{enumerate}
    \item The user interacts with the Streamlit chatbot.
    \item The chatbot collects answers and stores them as facts.
    \item The CSV dataset provides laptop knowledge.
    \item Laptop descriptions are stored in ChromaDB as vectors.
    \item A query is generated from user facts.
    \item ChromaDB retrieves relevant laptops.
    \item The reasoning engine applies KRR rules.
    \item The final recommendation and alternatives are displayed.
\end{enumerate}

\section{Main Modules}

\begin{longtable}{|p{5cm}|p{9cm}|}
\hline
\textbf{Module} & \textbf{Purpose} \\
\hline
\texttt{app.py} & Main Streamlit application and chatbot interface. \\
\hline
\texttt{data\_loader.py} & Loads and validates the CSV dataset. \\
\hline
\texttt{chroma\_manager.py} & Manages ChromaDB, embeddings, storage, and retrieval. \\
\hline
\texttt{reasoning\_engine.py} & Applies KRR rules and ranks laptops. \\
\hline
\texttt{query\_builder.py} & Converts user facts into a search query. \\
\hline
\texttt{utils.py} & Contains helper functions for formatting and normalization. \\
\hline
\end{longtable}

\section{Expected Output}

The system produces:

\begin{itemize}
    \item Collected user facts.
    \item A generated retrieval query.
    \item Best laptop recommendation.
    \item Recommendation score.
    \item Laptop specifications.
    \item Strengths and limitations.
    \item Rules satisfied.
    \item Rules not satisfied.
    \item Top alternative laptops.
\end{itemize}

\section{Why This Project Fits KRR}

This project fits the Knowledge Representation and Reasoning domain because it uses facts, rules, and inference. User answers and laptop specifications are represented as knowledge. The reasoning engine applies rules to infer the most suitable laptop. The result is explainable because the system shows the reasoning behind the recommendation.

\section{Limitations}

\begin{itemize}
    \item The dataset contains a limited number of laptop records.
    \item The hash-based embedding method is lightweight but less powerful than transformer embeddings.
    \item Rule weights are manually assigned.
    \item The recommendation quality depends on the accuracy of the CSV dataset.
\end{itemize}

\section{Future Enhancements}

\begin{itemize}
    \item Add a larger laptop dataset.
    \item Add more detailed rules for processors, GPU performance, and battery hours.
    \item Add comparison charts for recommended laptops.
    \item Add an admin panel to insert new laptop records.
    \item Improve embedding quality using transformer models if enough system resources are available.
    \item Allow users to adjust the importance of budget, performance, portability, and brand.
\end{itemize}

\section{Conclusion}

The KRR Laptop Recommendation Chatbot is an explainable recommendation system that combines Streamlit, ChromaDB, local embeddings, and rule-based reasoning. It demonstrates how user requirements and laptop specifications can be represented as facts and processed through KRR techniques to generate meaningful recommendations.

\end{document}
