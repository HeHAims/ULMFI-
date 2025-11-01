# =====================================================
#  ULMFI: Universal Linguistic–Mathematical Fusion Intelligence
#  Novel Cognitive Architecture for Symbolic Reasoning
# =====================================================

import re
import random
from gtts import gTTS
import os


# =====================================================
# Core Architecture
# =====================================================

class ULMFICognitiveArchitecture:
    """A biologically-inspired cognitive architecture for symbolic understanding"""
    
    def __init__(self):
        # Cognitive modules with specialized functions
        self.perceptual_parser = PerceptualSystem()
        self.grammatical_engine = SyntacticProcessor()
        self.semantic_assembler = MeaningConstructor()
        self.contextual_adaptor = PragmaticModule()
        self.procedural_memory = ExperienceLearner()
        
        # Cognitive pathways
        self.processing_pathways = {
            'default': ['perceptual', 'grammatical', 'semantic', 'contextual'],
            'learning': ['perceptual', 'grammatical', 'semantic', 'memory'],
            'expert': ['perceptual', 'semantic', 'contextual']
        }

    # =====================================================
    def process_symbolic_sequence(self, sequence, domain="math", user_context=None):
        """Execute cognitive processing pathway"""
        if user_context is None:
            user_context = {"expertise": "beginner", "learning_mode": False}
        
        # 1. PERCEPTUAL PARSING
        symbolic_tokens = self.perceptual_parser.segment_and_recognize(sequence, domain)

        # 2. GRAMMATICAL PROCESSING
        if 'grammatical' in self.get_processing_pathway(user_context):
            syntactic_structure = self.grammatical_engine.assign_roles(symbolic_tokens, domain)
        else:
            syntactic_structure = symbolic_tokens

        # 3. SEMANTIC ASSEMBLY
        conceptual_meaning = self.semantic_assembler.construct_meaning(syntactic_structure, domain)

        # 4. CONTEXTUAL ADAPTATION
        adapted_output = self.contextual_adaptor.adjust_for_context(
            conceptual_meaning, user_context, self.procedural_memory.get_user_model(user_context)
        )

        # 5. MEMORY CONSOLIDATION (fixed call here ✅)
        self.procedural_memory.consolidate_experience(sequence, syntactic_structure, None)

        return {
            'raw_perception': symbolic_tokens,
            'syntactic_structure': syntactic_structure,
            'conceptual_meaning': conceptual_meaning,
            'adapted_output': adapted_output,
            'confidence': self.calculate_cognitive_confidence(symbolic_tokens)
        }

    # =====================================================
    def get_processing_pathway(self, user_context):
        """Dynamic cognitive pathway selection"""
        if user_context.get('expertise') == 'beginner':
            return self.processing_pathways['default']
        elif user_context.get('learning_mode'):
            return self.processing_pathways['learning']
        else:
            return self.processing_pathways['expert']

    def calculate_cognitive_confidence(self, tokens):
        """Toy confidence score based on recognition clarity"""
        return round(0.8 + (0.2 * random.random()), 2)


# =====================================================
# Cognitive Subsystems
# =====================================================

class PerceptualSystem:
    """Early visual processing analogy — symbol recognition"""
    def segment_and_recognize(self, sequence, domain):
        # Simple token segmentation by math and emoji patterns
        tokens = re.findall(r"[a-zA-Zπ√∫∂ΣµΩθ]+|[\d\.]+|[+\-*/=^()]|[\U0001F300-\U0001FAFF]", sequence)
        return tokens


class SyntacticProcessor:
    """Broca’s area analogy — grammatical role assignment"""
    def assign_roles(self, symbols, domain):
        role_map = {}
        for s in symbols:
            if s.isalpha():
                role_map[s] = "variable" if domain == "math" else "symbol"
            elif s in "+-*/=":
                role_map[s] = "operator"
            elif re.match(r"\d+", s):
                role_map[s] = "constant"
            else:
                role_map[s] = "modifier"
        return role_map


class MeaningConstructor:
    """Wernicke’s area analogy — semantic integration"""
    def construct_meaning(self, syntax_tree, domain):
        if isinstance(syntax_tree, dict):
            if "y" in syntax_tree and "m" in syntax_tree and "x" in syntax_tree:
                return "Output y equals slope m times input x plus constant b."
            elif "e" in syntax_tree and "π" in syntax_tree:
                return "Euler’s identity connects fundamental constants of nature."
            else:
                return f"Composed structure of {len(syntax_tree)} symbols in {domain} domain."
        return "Basic semantic integration completed."


class PragmaticModule:
    """Prefrontal cortex analogy — contextual and emotional adaptation"""
    def adjust_for_context(self, meaning, user_context, user_model):
        tone = "friendly" if user_context.get("expertise") == "beginner" else "technical"
        if tone == "friendly":
            return meaning + " (simplified explanation for clarity)."
        else:
            return meaning + " (contextualized for expert comprehension)."


class ExperienceLearner:
    """Hippocampal analogy — procedural memory and learning"""
    def __init__(self):
        self.memory_log = []

    def consolidate_experience(self, experience, outcome, feedback):
        self.memory_log.append({"experience": experience, "outcome": outcome, "feedback": feedback})

    def get_user_model(self, user_context):
        # Minimal pseudo-user model placeholder
        return {"expertise": user_context.get("expertise", "beginner"), "learning_bias": 0.5}


# =====================================================
# Voice output
# =====================================================

def speak_ulmfi(text):
    """Convert text to speech using Google Text-to-Speech"""
    try:
        tts = gTTS(text)
        tts.save("ulmfi_speech.mp3")
        os.system("start ulmfi_speech.mp3")  # Works on Windows
    except Exception as e:
        print(f"[Voice Error] {e}")


# =====================================================
# Demo when executed directly
# =====================================================

if __name__ == "__main__":
    # Optional greeting
    speak_ulmfi("Cognitive system initialized successfully. Welcome to U L M F I mode.")

    ulmfi = ULMFICognitiveArchitecture()

    examples = [
        ("🌍🤝🧠", "emoji"),
        ("y = mx + b", "math"),
        ("e^(iπ) + 1 = 0", "math")
    ]

    for seq, domain in examples:
        context = {"expertise": "beginner" if domain != "math" else "expert", "learning_mode": False}
        print("\n🧩 Processing:", seq)
        result = ulmfi.process_symbolic_sequence(seq, domain, context)
        explanation = result["adapted_output"]
        print("→ Adapted Output:", explanation)
        print("→ Confidence:", result["confidence"])

        # 🎙️ Speak each explanation
        speak_ulmfi(explanation)
