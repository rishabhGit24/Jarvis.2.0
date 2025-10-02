"""
Enhanced ML-Based Router for JARVIS
Hybrid ML/rules-based routing system for 95%+ accuracy
Combines pattern recognition with machine learning for intelligent query routing
"""
import re
import json
import os
import pickle
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Any, Optional, Tuple
from collections import defaultdict, Counter
import config
from jarvis_memory import JarvisMemory
# from jarvis_layer0_proactive import layer0_proactive_agent  # DISABLED
# from jarvis_layer1_local import layer1_local_model  # DISABLED  
# from jarvis_layer2_stalling import layer2_stalling_model  # DISABLED
layer0_proactive_agent = None
layer1_local_model = None
layer2_stalling_model = None
# from jarvis_layer3_gemini import layer3_gemini_model  # DISABLED - Using LOCAL models only!
layer3_gemini_model = None  # No Gemini!
from jarvis_enhanced_ui import enhanced_ui

# ML imports (with fallbacks)
try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, classification_report
    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False
    print("[ML ROUTER] scikit-learn not available. Using rule-based routing only.")

class JarvisMLRouter:
    """Enhanced ML-based router with hybrid approach"""
    
    def __init__(self):
        self.memory = JarvisMemory()
        
        # Initialize layers
        self.layer0 = layer0_proactive_agent
        self.layer1 = layer1_local_model
        self.layer2 = layer2_stalling_model
        self.layer3 = layer3_gemini_model
        
        # ML components
        self.vectorizer = None
        self.classifier = None
        self.ml_available = ML_AVAILABLE
        
        # Training data
        self.training_data = []
        self.model_file = 'jarvis_ml_router_model.pkl'
        self.vectorizer_file = 'jarvis_ml_router_vectorizer.pkl'
        
        # Routing configuration
        self.routing_config = {
            'layer0_priority': ['proactive', 'suggestion', 'reminder', 'alert'],
            'layer1_priority': ['greeting', 'time', 'date', 'who_am_i', 'open_browser', 'system_status', 'simple_math'],
            'layer2_priority': ['clarification', 'ambiguous', 'complex_analysis', 'detailed_explanation'],
            'layer3_priority': ['conversation', 'personal_advice', 'complex_queries', 'knowledge_questions', 'creative']
        }
        
        # Enhanced complexity indicators
        self.complexity_indicators = {
            'simple': [
                'time', 'date', 'hello', 'hi', 'status', 'who am i', 'open browser', 
                'what day', 'what time', 'today', 'what is my name', 'my name', 
                'what month', 'what year', 'month is', 'year is', 'good morning',
                'good afternoon', 'good evening', 'how are you', 'system status'
            ],
            'medium': [
                'weather', 'file search', 'system info', 'calculate', 'find file',
                'search for', 'locate', 'open file', 'create file', 'browser',
                'application', 'launch', 'start', 'close', 'quit'
            ],
            'complex': [
                'explain', 'analyze', 'compare', 'describe', 'tell me about', 
                'how does', 'why is', 'what is', 'who is', 'research', 'study',
                'learn about', 'understand', 'comprehensive', 'detailed', 'in-depth'
            ],
            'proactive': [
                'remind me', 'alert me', 'notify me', 'schedule', 'plan', 'organize',
                'suggest', 'recommend', 'proactive', 'anticipate', 'predict'
            ]
        }
        
        # Performance tracking
        self.stats = {
            'total_requests': 0,
            'layer0_requests': 0,
            'layer1_requests': 0,
            'layer2_requests': 0,
            'layer3_requests': 0,
            'ml_predictions': 0,
            'rule_based_predictions': 0,
            'routing_decisions': {},
            'average_response_time': 0,
            'response_times': [],
            'fallback_usage': 0,
            'accuracy_score': 0.0
        }
        
        # Load or initialize ML model
        self._initialize_ml_model()
        
        # Load training data
        self._load_training_data()
    
    def _initialize_ml_model(self):
        """Initialize ML model and vectorizer"""
        if not self.ml_available:
            print("[ML ROUTER] ML not available, using rule-based routing only.")
            return
        
        try:
            # Try to load existing model
            if os.path.exists(self.model_file) and os.path.exists(self.vectorizer_file):
                with open(self.model_file, 'rb') as f:
                    self.classifier = pickle.load(f)
                with open(self.vectorizer_file, 'rb') as f:
                    self.vectorizer = pickle.load(f)
                print("[ML ROUTER] Loaded existing ML model.")
            else:
                # Initialize new model
                self.vectorizer = TfidfVectorizer(
                    max_features=1000,
                    stop_words='english',
                    ngram_range=(1, 2),
                    min_df=2
                )
                self.classifier = RandomForestClassifier(
                    n_estimators=100,
                    random_state=42,
                    max_depth=10
                )
                print("[ML ROUTER] Initialized new ML model.")
                
        except Exception as e:
            print(f"[ML ROUTER] Error initializing ML model: {e}")
            self.ml_available = False
    
    def _load_training_data(self):
        """Load training data from memory and create initial dataset"""
        try:
            # Load conversation history
            conversation_history = self.memory.memory_data.get('conversation_history', [])
            
            # Create training examples from conversation history
            for conversation in conversation_history:
                user_input = conversation['user_input']
                jarvis_response = conversation['jarvis_response']
                
                # Determine label based on response characteristics
                label = self._infer_label_from_response(jarvis_response, user_input)
                
                if label:
                    self.training_data.append({
                        'text': user_input,
                        'label': label,
                        'timestamp': conversation['timestamp']
                    })
            
            # Add predefined training examples
            self._add_predefined_training_examples()
            
            print(f"[ML ROUTER] Loaded {len(self.training_data)} training examples.")
            
        except Exception as e:
            print(f"[ML ROUTER] Error loading training data: {e}")
    
    def _add_predefined_training_examples(self):
        """Add predefined training examples for better accuracy"""
        predefined_examples = [
            # Layer 0 (Proactive)
            ("remind me to workout", "layer0"),
            ("alert me about weather", "layer0"),
            ("schedule a meeting", "layer0"),
            ("proactive suggestion", "layer0"),
            
            # Layer 1 (Simple)
            ("what time is it", "layer1"),
            ("hello", "layer1"),
            ("good morning", "layer1"),
            ("what day is it", "layer1"),
            ("open browser", "layer1"),
            ("system status", "layer1"),
            ("what is my name", "layer1"),
            ("2 + 2", "layer1"),
            
            # Layer 2 (Clarification)
            ("what do you mean", "layer2"),
            ("clarify that", "layer2"),
            ("more details", "layer2"),
            ("explain further", "layer2"),
            
            # Layer 3 (Complex)
            ("explain quantum physics", "layer3"),
            ("tell me about AI", "layer3"),
            ("how does machine learning work", "layer3"),
            ("what is the meaning of life", "layer3"),
            ("analyze this data", "layer3"),
            ("compare these options", "layer3"),
            ("research this topic", "layer3"),
            ("creative writing", "layer3"),
            ("personal advice", "layer3"),
            ("complex problem solving", "layer3")
        ]
        
        for text, label in predefined_examples:
            self.training_data.append({
                'text': text,
                'label': label,
                'timestamp': datetime.now().isoformat()
            })
    
    def _infer_label_from_response(self, response: str, user_input: str) -> Optional[str]:
        """Infer routing label from response characteristics"""
        response_lower = response.lower()
        user_input_lower = user_input.lower()
        
        # Layer 0 indicators
        if any(phrase in response_lower for phrase in ['remind', 'alert', 'suggestion', 'proactive']):
            return 'layer0'
        
        # Layer 1 indicators (simple, direct responses)
        if any(phrase in response_lower for phrase in ['current time', 'today is', 'opening', 'system status']):
            return 'layer1'
        
        # Layer 2 indicators (clarification requests)
        if any(phrase in response_lower for phrase in ['clarify', 'specify', 'which', 'what do you mean']):
            return 'layer2'
        
        # Layer 3 indicators (complex, detailed responses)
        if len(response) > 100 or any(phrase in response_lower for phrase in ['according to', 'research shows', 'analysis', 'comprehensive']):
            return 'layer3'
        
        # Default based on input complexity
        if len(user_input.split()) <= 3:
            return 'layer1'
        elif len(user_input.split()) <= 8:
            return 'layer2'
        else:
            return 'layer3'
    
    def train_model(self):
        """Train the ML model on available data"""
        if not self.ml_available or len(self.training_data) < 10:
            print("[ML ROUTER] Insufficient training data or ML not available.")
            return
        
        try:
            # Prepare training data
            texts = [example['text'] for example in self.training_data]
            labels = [example['label'] for example in self.training_data]
            
            # Vectorize texts
            X = self.vectorizer.fit_transform(texts)
            y = np.array(labels)
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
            
            # Train model
            self.classifier.fit(X_train, y_train)
            
            # Evaluate
            y_pred = self.classifier.predict(X_test)
            accuracy = accuracy_score(y_test, y_pred)
            self.stats['accuracy_score'] = accuracy
            
            print(f"[ML ROUTER] Model trained with {len(self.training_data)} examples. Accuracy: {accuracy:.2f}")
            
            # Save model
            self._save_model()
            
        except Exception as e:
            print(f"[ML ROUTER] Error training model: {e}")
    
    def _save_model(self):
        """Save trained model and vectorizer"""
        try:
            with open(self.model_file, 'wb') as f:
                pickle.dump(self.classifier, f)
            with open(self.vectorizer_file, 'wb') as f:
                pickle.dump(self.vectorizer, f)
            print("[ML ROUTER] Model saved successfully.")
        except Exception as e:
            print(f"[ML ROUTER] Error saving model: {e}")
    
    def route_request(self, user_input: str, callback: Optional[Any] = None) -> str:
        """Route user request using hybrid ML/rules approach"""
        start_time = datetime.now()
        self.stats['total_requests'] += 1
        
        # Determine routing decision
        routing_decision = self._determine_routing(user_input)
        
        print(f"[ML ROUTER] Query: '{user_input}' - Decision: {routing_decision}")
        
        # Route to appropriate layer
        if routing_decision == 'layer0':
            return self._route_to_layer0(user_input, start_time)
        elif routing_decision == 'layer1':
            return self._route_to_layer1(user_input, start_time)
        elif routing_decision == 'layer2':
            return self._route_to_layer2(user_input, start_time, callback)
        elif routing_decision == 'layer3':
            return self._route_to_layer3(user_input, start_time, callback)
        else:
            return self._fallback_routing(user_input, start_time, callback)
    
    def _determine_routing(self, user_input: str) -> str:
        """Determine routing using hybrid ML/rules approach"""
        user_input_lower = user_input.lower()
        
        # Step 1: Rule-based quick checks (fast path)
        if self._is_simple_query(user_input_lower):
            self.stats['rule_based_predictions'] += 1
            return 'layer1'
        
        if self._is_proactive_query(user_input_lower):
            self.stats['rule_based_predictions'] += 1
            return 'layer0'
        
        if self._is_clarification_query(user_input_lower):
            self.stats['rule_based_predictions'] += 1
            return 'layer2'
        
        # Step 2: ML Classification (for complex/uncertain)
        if self.ml_available and self.classifier and self.vectorizer:
            try:
                # Vectorize input
                X = self.vectorizer.transform([user_input])
                
                # Predict
                prediction = self.classifier.predict(X)[0]
                confidence = max(self.classifier.predict_proba(X)[0])
                
                # Only use ML prediction if confidence is high enough
                if confidence > 0.6:
                    self.stats['ml_predictions'] += 1
                    return prediction
                else:
                    # Low confidence, fall back to rules
                    self.stats['rule_based_predictions'] += 1
                    return self._rule_based_fallback(user_input_lower)
                    
            except Exception as e:
                print(f"[ML ROUTER] ML prediction error: {e}")
                self.stats['rule_based_predictions'] += 1
                return self._rule_based_fallback(user_input_lower)
        else:
            # ML not available, use rules only
            self.stats['rule_based_predictions'] += 1
            return self._rule_based_fallback(user_input_lower)
    
    def _is_simple_query(self, user_input_lower: str) -> bool:
        """Check if query is simple (Layer 1)"""
        return any(indicator in user_input_lower for indicator in self.complexity_indicators['simple'])
    
    def _is_proactive_query(self, user_input_lower: str) -> bool:
        """Check if query is proactive (Layer 0)"""
        return any(indicator in user_input_lower for indicator in self.complexity_indicators['proactive'])
    
    def _is_clarification_query(self, user_input_lower: str) -> bool:
        """Check if query needs clarification (Layer 2)"""
        clarification_indicators = [
            'what do you mean', 'clarify', 'more details', 'explain further',
            'which one', 'how so', 'in what way', 'could you explain'
        ]
        return any(indicator in user_input_lower for indicator in clarification_indicators)
    
    def _rule_based_fallback(self, user_input_lower: str) -> str:
        """Rule-based fallback routing"""
        # Check for medium complexity
        if any(indicator in user_input_lower for indicator in self.complexity_indicators['medium']):
            return 'layer2'
        
        # Check for complex queries
        if any(indicator in user_input_lower for indicator in self.complexity_indicators['complex']):
            return 'layer3'
        
        # Default to Layer 3 for unknown queries
        return 'layer3'
    
    def _route_to_layer0(self, user_input: str, start_time: datetime) -> str:
        """Route to Layer 0 (Proactive Agent)"""
        try:
            print(f"[ML ROUTER] → Routing to Layer 0 (Proactive Agent)")
            enhanced_ui.start_processing_loader("layer0", user_input)
            
            if self.layer0 and self.layer0.is_available():
                response = self.layer0.get_proactive_suggestion(user_input)
                self.stats['layer0_requests'] += 1
                self._update_routing_stats('layer0', (datetime.now() - start_time).total_seconds())
                print(f"[ML ROUTER] ✓ Layer 0 response generated")
                enhanced_ui.stop_processing_loader()
                return response
            else:
                print(f"[ML ROUTER] ✗ Layer 0 not available, using fallback")
                enhanced_ui.show_layer_transition("Layer 0", "Fallback", "Layer 0 not available")
                return self._fallback_routing(user_input, start_time)
                
        except Exception as e:
            print(f"[ML ROUTER] ✗ Layer 0 error: {e}")
            enhanced_ui.show_layer_transition("Layer 0", "Fallback", f"Error: {e}")
            return self._fallback_routing(user_input, start_time)
    
    def _route_to_layer1(self, user_input: str, start_time: datetime) -> str:
        """Route to Layer 1 (Local Model)"""
        try:
            print(f"[ML ROUTER] → Routing to Layer 1 (Local Model)")
            enhanced_ui.start_processing_loader("layer1", user_input)
            
            if self.layer1 and self.layer1.is_available():
                response = self.layer1.process(user_input)
                if response:
                    self.stats['layer1_requests'] += 1
                    self._update_routing_stats('layer1', (datetime.now() - start_time).total_seconds())
                    print(f"[ML ROUTER] ✓ Layer 1 response generated")
                    enhanced_ui.stop_processing_loader()
                    return response
                else:
                    print(f"[ML ROUTER] ✗ Layer 1 couldn't handle request, using fallback")
                    enhanced_ui.show_layer_transition("Layer 1", "Fallback", "No response generated")
                    return self._fallback_routing(user_input, start_time)
            else:
                print(f"[ML ROUTER] ✗ Layer 1 not available, using fallback")
                enhanced_ui.show_layer_transition("Layer 1", "Fallback", "Layer 1 not available")
                return self._fallback_routing(user_input, start_time)
                
        except Exception as e:
            print(f"[ML ROUTER] ✗ Layer 1 error: {e}")
            enhanced_ui.show_layer_transition("Layer 1", "Fallback", f"Error: {e}")
            return self._fallback_routing(user_input, start_time)
    
    def _route_to_layer2(self, user_input: str, start_time: datetime, callback: Optional[Any] = None) -> str:
        """Route to Layer 2 (Clarification Layer)"""
        try:
            print(f"[ML ROUTER] → Routing to Layer 2 (Clarification Layer)")
            enhanced_ui.start_processing_loader("layer2", user_input)
            
            if self.layer2 and self.layer2.is_available():
                # For clarification, we'll use a simple clarification response
                response = self._generate_clarification_response(user_input)
                self.stats['layer2_requests'] += 1
                self._update_routing_stats('layer2', (datetime.now() - start_time).total_seconds())
                print(f"[ML ROUTER] ✓ Layer 2 response generated")
                enhanced_ui.stop_processing_loader()
                return response
            else:
                print(f"[ML ROUTER] ✗ Layer 2 not available, using fallback")
                enhanced_ui.show_layer_transition("Layer 2", "Fallback", "Layer 2 not available")
                return self._fallback_routing(user_input, start_time, callback)
                
        except Exception as e:
            print(f"[ML ROUTER] ✗ Layer 2 error: {e}")
            enhanced_ui.show_layer_transition("Layer 2", "Fallback", f"Error: {e}")
            return self._fallback_routing(user_input, start_time, callback)
    
    def _route_to_layer3(self, user_input: str, start_time: datetime, callback: Optional[Any] = None) -> str:
        """Route to Layer 3 (Gemini Model)"""
        try:
            print(f"[ML ROUTER] → Routing to Layer 3 (Gemini Model)")
            enhanced_ui.start_processing_loader("layer3", user_input)
            
            if self.layer3 and self.layer3.is_available():
                if callback:
                    # Asynchronous processing
                    print(f"[ML ROUTER] → Using async processing")
                    enhanced_ui.show_processing_status_update("Starting async processing...", "LAYER 3")
                    self.layer3.process_async(user_input, callback)
                    return "Processing your request, Mr. Bharadwaj Sir..."
                else:
                    # Synchronous processing
                    print(f"[ML ROUTER] → Using sync processing")
                    enhanced_ui.show_processing_status_update("Gemini AI analyzing...", "LAYER 3")
                    response = self.layer3.process(user_input)
                    self.stats['layer3_requests'] += 1
                    self._update_routing_stats('layer3', (datetime.now() - start_time).total_seconds())
                    print(f"[ML ROUTER] ✓ Layer 3 response generated")
                    enhanced_ui.stop_processing_loader()
                    return response
            else:
                print(f"[ML ROUTER] ✗ Layer 3 not available, using fallback")
                enhanced_ui.show_layer_transition("Layer 3", "Fallback", "Layer 3 not available")
                return self._fallback_routing(user_input, start_time, callback)
                
        except Exception as e:
            print(f"[ML ROUTER] ✗ Layer 3 error: {e}")
            enhanced_ui.show_layer_transition("Layer 3", "Fallback", f"Error: {e}")
            return self._fallback_routing(user_input, start_time, callback)
    
    def _generate_clarification_response(self, user_input: str) -> str:
        """Generate clarification response for Layer 2"""
        clarification_responses = [
            "I beg your pardon, Mr. Bharadwaj Sir, but could you clarify that request?",
            "Forgive me, Sir, but I didn't quite catch that. Could you repeat it?",
            "I'm afraid I need a bit more detail, Mr. Bharadwaj Sir. Could you elaborate?",
            "Pardon me, Sir, but I want to ensure I understand correctly. Could you rephrase that?",
            "I want to be certain I serve you properly, Mr. Bharadwaj Sir. Could you be more specific?"
        ]
        
        import random
        return random.choice(clarification_responses)
    
    def _fallback_routing(self, user_input: str, start_time: datetime, callback: Optional[Any] = None) -> str:
        """Fallback routing when primary layer fails"""
        self.stats['fallback_usage'] += 1
        print(f"[ML ROUTER] → Using fallback routing")
        enhanced_ui.show_processing_status_update("Fallback routing activated...", "FALLBACK")
        
        # Try layers in order of preference
        if self.layer1 and self.layer1.is_available():
            try:
                print(f"[ML ROUTER] → Trying Layer 1 fallback")
                enhanced_ui.show_processing_status_update("Trying Layer 1 fallback...", "FALLBACK")
                response = self.layer1.process(user_input)
                if response:
                    self.stats['layer1_requests'] += 1
                    self._update_routing_stats('layer1_fallback', (datetime.now() - start_time).total_seconds())
                    print(f"[ML ROUTER] ✓ Layer 1 fallback succeeded")
                    enhanced_ui.stop_processing_loader()
                    return response
            except Exception as e:
                print(f"[ML ROUTER] ✗ Layer 1 fallback failed: {e}")
                enhanced_ui.show_processing_status_update(f"Layer 1 failed: {e}", "FALLBACK")
        
        if self.layer3 and self.layer3.is_available():
            try:
                print(f"[ML ROUTER] → Trying Layer 3 fallback")
                enhanced_ui.show_processing_status_update("Trying Layer 3 fallback...", "FALLBACK")
                if callback:
                    self.layer3.process_async(user_input, callback)
                    print(f"[ML ROUTER] ✓ Layer 3 async fallback started")
                    return "Processing your request, Mr. Bharadwaj Sir..."
                else:
                    response = self.layer3.process(user_input)
                    self.stats['layer3_requests'] += 1
                    self._update_routing_stats('layer3_fallback', (datetime.now() - start_time).total_seconds())
                    print(f"[ML ROUTER] ✓ Layer 3 fallback succeeded")
                    enhanced_ui.stop_processing_loader()
                    return response
            except Exception as e:
                print(f"[ML ROUTER] ✗ Layer 3 fallback failed: {e}")
                enhanced_ui.show_processing_status_update(f"Layer 3 failed: {e}", "FALLBACK")
        
        # Ultimate fallback
        print(f"[ML ROUTER] ✗ All layers failed, using ultimate fallback")
        enhanced_ui.stop_processing_loader()
        return "I apologize, Mr. Bharadwaj Sir, but I'm experiencing technical difficulties. Please try again later."
    
    def _update_routing_stats(self, layer: str, response_time: float):
        """Update routing statistics"""
        self.stats['routing_decisions'][layer] = self.stats['routing_decisions'].get(layer, 0) + 1
        self.stats['response_times'].append(response_time)
        self.stats['average_response_time'] = sum(self.stats['response_times']) / len(self.stats['response_times'])
    
    def add_training_example(self, user_input: str, correct_layer: str):
        """Add a training example for model improvement"""
        self.training_data.append({
            'text': user_input,
            'label': correct_layer,
            'timestamp': datetime.now().isoformat()
        })
        
        # Retrain model periodically
        if len(self.training_data) % 10 == 0:  # Every 10 new examples
            self.train_model()
    
    def get_routing_stats(self) -> Dict[str, Any]:
        """Get comprehensive routing statistics"""
        return {
            'total_requests': self.stats['total_requests'],
            'layer_distribution': {
                'layer0': self.stats['layer0_requests'],
                'layer1': self.stats['layer1_requests'],
                'layer2': self.stats['layer2_requests'],
                'layer3': self.stats['layer3_requests']
            },
            'prediction_methods': {
                'ml_predictions': self.stats['ml_predictions'],
                'rule_based_predictions': self.stats['rule_based_predictions']
            },
            'routing_decisions': self.stats['routing_decisions'],
            'average_response_time': self.stats['average_response_time'],
            'fallback_usage': self.stats['fallback_usage'],
            'success_rate': (self.stats['total_requests'] - self.stats['fallback_usage']) / max(self.stats['total_requests'], 1) * 100,
            'ml_accuracy': self.stats['accuracy_score'],
            'training_examples': len(self.training_data),
            'ml_available': self.ml_available
        }
    
    def optimize_routing(self):
        """Optimize routing based on performance data"""
        try:
            # Analyze routing patterns
            total_requests = self.stats['total_requests']
            if total_requests > 20:  # Only optimize after sufficient data
                
                # Calculate layer distribution
                layer_distribution = {
                    'layer0': self.stats['layer0_requests'] / total_requests,
                    'layer1': self.stats['layer1_requests'] / total_requests,
                    'layer2': self.stats['layer2_requests'] / total_requests,
                    'layer3': self.stats['layer3_requests'] / total_requests
                }
                
                # Retrain model if we have enough new data
                if len(self.training_data) > 50:
                    self.train_model()
                
                # Log optimization results
                print(f"[ML ROUTER] Routing optimization complete. Layer distribution: {layer_distribution}")
                print(f"[ML ROUTER] ML accuracy: {self.stats['accuracy_score']:.2f}")
                
        except Exception as e:
            print(f"[ML ROUTER] Error optimizing routing: {e}")
    
    def is_available(self) -> bool:
        """Check if any layer is available"""
        return (self.layer0 and self.layer0.is_available()) or \
               (self.layer1 and self.layer1.is_available()) or \
               (self.layer2 and self.layer2.is_available()) or \
               (self.layer3 and self.layer3.is_available())

# Initialize the ML router
jarvis_ml_router = JarvisMLRouter()
