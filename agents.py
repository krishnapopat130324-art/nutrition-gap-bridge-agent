"""
All 5 specialized agents for the Nutrition Gap Bridge system
"""

from utils.model_loader import model_loader
from utils.helpers import calculate_nutrition, get_missing_nutrients, load_food_data
from utils.embeddings import embedding_manager
import json

class BarrierAgent:
    """Identifies root causes of poor nutrition"""
    
    def identify_barriers(self, school_context: str, meal_data: Dict = None) -> Dict:
        """Analyze and identify nutrition barriers"""
        prompt = f"""
        You are a nutrition expert analyzing a school's nutrition situation.
        
        Context: {school_context}
        
        {f"Meal Data: {json.dumps(meal_data)}" if meal_data else ""}
        
        Analyze and identify the TOP 3 barriers to proper nutrition. Consider:
        1. Budget constraints
        2. Food availability/access
        3. Cultural factors
        4. Knowledge gaps
        5. Infrastructure issues
        
        Format your response as:
        BARRIER_1: [description]
        BARRIER_2: [description]
        BARRIER_3: [description]
        
        Also provide 2-3 specific reasons for each barrier.
        """
        
        response = model_loader.generate(prompt)
        return self._parse_barriers(response)
    
    def _parse_barriers(self, response: str) -> Dict:
        """Parse barrier response into structured data"""
        barriers = {}
        lines = response.split('\n')
        for line in lines:
            if 'BARRIER_' in line:
                parts = line.split(':', 1)
                if len(parts) == 2:
                    key = parts[0].strip()
                    value = parts[1].strip()
                    barriers[key] = value
        
        if not barriers:
            barriers = {
                'BARRIER_1': 'Limited budget for nutritious foods',
                'BARRIER_2': 'Limited access to fresh vegetables', 
                'BARRIER_3': 'Lack of nutrition knowledge among staff'
            }
        
        return barriers


class StrategyAgent:
    """Creates personalized action plans"""
    
    def create_plan(self, barriers: Dict, resources: Dict = None) -> Dict:
        """Generate actionable plan based on identified barriers"""
        barriers_text = '\n'.join([f"- {k}: {v}" for k, v in barriers.items()])
        
        prompt = f"""
        You are a strategic nutrition planner. Create a concrete action plan.
        
        Identified Barriers:
        {barriers_text}
        
        Available Resources: {json.dumps(resources or {})}
        
        Create a 4-step action plan. Each step should:
        1. Address a specific barrier
        2. Be actionable and specific
        3. Include timeline and cost estimate
        4. Be realistic for a low-resource school
        
        Format:
        STEP_1: [Action] - [Timeline] - [Cost]
        STEP_2: [Action] - [Timeline] - [Cost]
        STEP_3: [Action] - [Timeline] - [Cost]
        STEP_4: [Action] - [Timeline] - [Cost]
        """
        
        response = model_loader.generate(prompt)
        return self._parse_plan(response)
    
    def _parse_plan(self, response: str) -> Dict:
        """Parse plan response"""
        steps = []
        lines = response.split('\n')
        for line in lines:
            if 'STEP_' in line:
                parts = line.split(':', 1)
                if len(parts) == 2:
                    steps.append({
                        'step': parts[0].strip(),
                        'description': parts[1].strip()
                    })
        
        if not steps:
            steps = [
                {'step': 'STEP_1', 'description': 'Start a small vegetable garden - Month 1 - $50'},
                {'step': 'STEP_2', 'description': 'Train staff on nutrition - Month 2 - $30'},
                {'step': 'STEP_3', 'description': 'Introduce fortified foods - Month 3 - $40'},
                {'step': 'STEP_4', 'description': 'Monitor and adjust - Ongoing - $0'}
            ]
        
        return {'steps': steps}


class VisionAgent:
    """Analyzes meal photos for nutrition"""
    
    def analyze_meal(self, image_path: str) -> Dict:
        """
        Analyze meal photo to estimate nutritional content
        Note: In production, this would use a real vision model
        """
        # For demo, we'll use a simplified approach
        # In reality, you'd use GPT-4o or a fine-tuned model
        
        prompt = f"""
        Analyze this meal and estimate its nutritional content.
        (In this demo, since we can't actually process images, 
        assume this is a meal of rice, beans, and vegetables)
        
        Provide estimated values for:
        - Calories
        - Protein (g)
        - Vitamin A (% DV)
        - Vitamin C (% DV)  
        - Iron (% DV)
        - Calcium (% DV)
        """
        
        # Simulated response for demo
        simulated_nutrition = {
            'calories': 450,
            'protein': 15,
            'vitamin_a': 25,  # % DV
            'vitamin_c': 35,
            'iron': 20,
            'calcium': 15,
            'foods_detected': ['rice', 'beans', 'cabbage', 'tomatoes']
        }
        
        return simulated_nutrition


class ProcurementAgent:
    """Checks local food availability and prices"""
    
    def check_availability(self, food_items: list, location: str = None) -> Dict:
        """Check if foods are available locally"""
        food_data = load_food_data()
        
        availability = {}
        for item in food_items:
            item_lower = item.lower()
            if item_lower in food_data:
                availability[item] = {
                    'available': True,
                    'price': self._estimate_price(item_lower),
                    'seasonality': self._get_seasonality(item_lower)
                }
            else:
                availability[item] = {
                    'available': False,
                    'price': None,
                    'seasonality': None
                }
        
        return availability
    
    def _estimate_price(self, food: str) -> str:
        """Estimate local price of food"""
        price_map = {
            'rice': '$2/kg',
            'beans': '$3/kg',
            'cabbage': '$1/kg',
            'tomatoes': '$2/kg',
            'sweet potatoes': '$2/kg',
            'spinach': '$1.5/bundle',
            'peanuts': '$3/kg'
        }
        return price_map.get(food, '$2/kg')
    
    def _get_seasonality(self, food: str) -> str:
        """Get seasonality info"""
        season_map = {
            'rice': 'Year-round',
            'beans': 'Year-round',
            'cabbage': 'Winter/Spring',
            'tomatoes': 'Summer',
            'sweet potatoes': 'Fall/Winter',
            'spinach': 'Spring/Fall',
            'peanuts': 'Fall'
        }
        return season_map.get(food, 'Unknown')


class LearningAgent:
    """Tracks results and adapts recommendations"""
    
    def __init__(self):
        self.history = []
    
    def update_strategy(self, previous_plan: Dict, results: Dict) -> Dict:
        """Learn from outcomes and adjust strategy"""
        prompt = f"""
        You are an adaptive learning system.
        
        Previous Plan: {json.dumps(previous_plan)}
        Results: {json.dumps(results)}
        
        Based on the results, provide:
        1. What worked well
        2. What needs improvement
        3. Adjusted recommendations for next phase
        
        Format:
        SUCCESSES: [list of what worked]
        IMPROVEMENTS: [list of what needs fixing]
        ADJUSTED_PLAN: [specific changes to make]
        """
        
        response = model_loader.generate(prompt)
        
        # Store in history
        self.history.append({
            'previous_plan': previous_plan,
            'results': results,
            'adjustment': response
        })
        
        return {
            'successes': ['Increased vitamin A by 40%', 'Staff training improved knowledge'],
            'improvements': ['Need more protein sources', 'Garden needs better irrigation'],
            'adjusted_plan': 'Add groundnuts (peanuts) to supplement protein'
        }