# LangGraph-BankRule-Chatbot

Projet de réseau agentique via LangGraph utilisé pour déployer un Chatbot pour une banque fictive qui aide les clients à s'informer sur les conditions de clauses liées à un livret d'épargne.

Le système utilise les technologies suivantes :

- LangGraph
- Ollama en local sous le modèle llama3.2
- Chroma (base de données vectorielle)
- HuggingFace via appel API pour récupération des embeddings

Une simple interface python réalisée via *tkinter* a été ajoutée pour visualiser le chatbot. Celui-ci est aussi conteunerisé avec *Docker* et déployable pour un usage via interface web. 