"""
RuneLite authentic color palette extracted from ColorScheme.java
"""

class RuneLiteColors:
    """RuneLite color constants with authentic theme colors"""
    
    # Brand Colors
    BRAND_ORANGE = '#DC8A00'
    
    # Gray Scale
    DARKER_GRAY = '#1E1E1E'
    DARK_GRAY = '#282828'
    MEDIUM_GRAY = '#4D4D4D'
    LIGHT_GRAY = '#A5A5A5'
    
    # UI Colors
    TEXT = '#C6C6C6'
    BORDER = '#171717'
    
    # Hover Colors
    HOVER_DARK = '#232323'
    HOVER_DARKER = '#3C3C3C'
    
    # Progress/Status Colors
    PROGRESS_COMPLETE = '#37F046'
    PROGRESS_ERROR = '#E61E1E'
    PROGRESS_INPROGRESS = '#E6961E'
    
    # Grand Exchange Colors
    GE_PRICE = '#6EE16E'
    GE_ALCH = '#F0CF7B'
    GE_LIMIT = '#32A0FA'
    
    @classmethod
    def get_color_dict(cls):
        """Return all colors as a dictionary for easy access"""
        return {
            'brand_orange': cls.BRAND_ORANGE,
            'darker_gray': cls.DARKER_GRAY,
            'dark_gray': cls.DARK_GRAY,
            'medium_gray': cls.MEDIUM_GRAY,
            'light_gray': cls.LIGHT_GRAY,
            'text': cls.TEXT,
            'border': cls.BORDER,
            'hover_dark': cls.HOVER_DARK,
            'hover_darker': cls.HOVER_DARKER,
            'progress_complete': cls.PROGRESS_COMPLETE,
            'progress_error': cls.PROGRESS_ERROR,
            'progress_inprogress': cls.PROGRESS_INPROGRESS,
            'ge_price': cls.GE_PRICE,
            'ge_alch': cls.GE_ALCH,
            'ge_limit': cls.GE_LIMIT
        }