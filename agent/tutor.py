# agent/tutor.py
from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv

load_dotenv()

class QuantumTutor:
    def __init__(self, model="gemini-2.5-flash"):
        self.llm = ChatGoogleGenerativeAI(
            model=model,
            google_api_key=os.environ.get("GOOGLE_API_KEY"),
        )
        self.conversation_history = []

    def explain_results(self, results: dict, spec: dict) -> str:
        prompt = f"""
        A student ran a quantum computing lab with the following specification: {spec}.
        The results of the experiment were: {results}.

        Please explain what these results mean in beginner-friendly terms to intermediate terms.
        Focus on the underlying quantum physics principles with light analogue.
        Finally, suggest a logical next step or a follow-up experiment the student could try.
        """
        response = self.llm.invoke(prompt)
        return response.content

    def chat(self, user_input: str, context: dict = None) -> str:
        """
        Handle conversational interaction with the user.
        
        Args:
            user_input (str): The user's question or message
            context (dict): Optional context about the current experiment
            
        Returns:
            str: The tutor's response
        """
        # Add user input to conversation history
        self.conversation_history.append({"role": "user", "content": user_input})
        
        # Build context-aware prompt
        context_str = ""
        if context:
            context_str = f"\nCurrent experiment context: {context}"
        
        # Include recent conversation history for context
        history_str = ""
        if self.conversation_history:
            recent_history = self.conversation_history[-4:]  # Last 2 exchanges
            history_str = "\nRecent conversation history:\n"
            for msg in recent_history:
                role = "Student" if msg["role"] == "user" else "Tutor"
                history_str += f"{role}: {msg['content']}\n"
        
        prompt = f"""
        You are an expert quantum computing tutor helping students understand quantum physics concepts.
        {context_str}
        {history_str}
        
        Student's question: {user_input}
        
        Please provide a clear, beginner-friendly explanation. If the question is about a specific 
        quantum concept, explain it with analogies where possible. If the question is about the 
        current experiment, relate your explanation to what they're observing.
        
        Keep your response concise but thorough. If the student asks a follow-up question, 
        reference the previous conversation appropriately.
        """
        
        response = self.llm.invoke(prompt)
        tutor_response = response.content
        
        # Add tutor response to conversation history
        self.conversation_history.append({"role": "assistant", "content": tutor_response})
        
        return tutor_response

    def get_conversation_history(self) -> list:
        """Return the conversation history."""
        return self.conversation_history.copy()

    def clear_conversation_history(self):
        """Clear the conversation history."""
        self.conversation_history = []
        
    def provide_guidance(self, circuit_ops: list, current_state: str) -> str:
        """
        Provide step-by-step guidance for the current circuit.
        
        Args:
            circuit_ops (list): List of operations in the current circuit
            current_state (str): Current state of the qubit
            
        Returns:
            str: Guidance message
        """
        if not circuit_ops:
            return "Start by adding a quantum gate to your circuit. Try the Hadamard (H) gate to create a superposition state."
        
        prompt = f"""
        A student is building a quantum circuit with the following operations: {circuit_ops}.
        The current state is |{current_state}⟩.
        
        Provide step-by-step guidance on:
        1. What the current circuit does
        2. What might be a logical next step
        3. What the student should observe in the visualizations
        
        Keep your guidance beginner-friendly and focus on building intuition.
        """
        
        response = self.llm.invoke(prompt)
        return response.content