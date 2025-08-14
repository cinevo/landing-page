"""
Custom exceptions for Cinevo
"""

class CinevoException(Exception):
    """Base exception for Cinevo operations"""
    pass

class ContentAnalysisError(CinevoException):
    """Error during content analysis"""
    pass

class ScriptGenerationError(CinevoException):
    """Error during script generation"""
    pass

class VoiceoverError(CinevoException):
    """Error during voiceover generation"""
    pass

class VideoProductionError(CinevoException):
    """Error during video production"""
    pass

class APIError(CinevoException):
    """Error with external API calls"""
    pass
