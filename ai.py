from fastapi import APIRouter

router = APIRouter()


@router.post('/assistant')
def ai_assistant(payload: dict):
    text = str(payload.get('query', '')).lower()
    if 'spicy' in text:
        recommendation = 'Spicy biryani with raita'
    elif 'healthy' in text:
        recommendation = 'Grilled chicken bowl with quinoa salad'
    elif 'budget' in text or 'under' in text:
        recommendation = 'Budget combo: fried rice and spring rolls'
    else:
        recommendation = 'Try a chef special bowl'
    return {'recommendation': recommendation, 'mode': 'ai-assisted'}


@router.post('/nutrition')
def ai_nutrition(payload: dict):
    return {
        'calories': 540,
        'protein': 31,
        'carbohydrates': 68,
        'fat': 18,
        'sugar': 8,
        'health_score': 86,
        'alternatives': ['Veggie wrap', 'Grilled chicken sandwich'],
    }
