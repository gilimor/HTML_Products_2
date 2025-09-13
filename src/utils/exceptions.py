#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Custom Exceptions Module
========================

Custom exception classes for the Limor Shaked system.
"""

from typing import Optional, Dict, Any, List
from datetime import datetime


class LimorShakedError(Exception):
    """Base exception class for Limor Shaked system"""
    
    def __init__(self, message: str, error_code: Optional[str] = None, 
                 details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message = message
        self.error_code = error_code
        self.details = details or {}
        self.timestamp = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary"""
        return {
            'error_type': self.__class__.__name__,
            'message': self.message,
            'error_code': self.error_code,
            'details': self.details,
            'timestamp': self.timestamp
        }


class DatabaseError(LimorShakedError):
    """Database related errors"""
    pass


class ConfigurationError(LimorShakedError):
    """Configuration related errors"""
    pass


class ValidationError(LimorShakedError):
    """Data validation errors"""
    
    def __init__(self, message: str, field: Optional[str] = None, 
                 value: Optional[Any] = None, errors: Optional[List[str]] = None):
        super().__init__(message, error_code="VALIDATION_ERROR")
        self.field = field
        self.value = value
        self.errors = errors or []
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert validation error to dictionary"""
        result = super().to_dict()
        result.update({
            'field': self.field,
            'value': self.value,
            'errors': self.errors
        })
        return result


class FileOperationError(LimorShakedError):
    """File operation errors"""
    
    def __init__(self, message: str, file_path: Optional[str] = None, 
                 operation: Optional[str] = None):
        super().__init__(message, error_code="FILE_OPERATION_ERROR")
        self.file_path = file_path
        self.operation = operation
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert file operation error to dictionary"""
        result = super().to_dict()
        result.update({
            'file_path': self.file_path,
            'operation': self.operation
        })
        return result


class MediaProcessingError(LimorShakedError):
    """Media processing errors"""
    
    def __init__(self, message: str, media_type: Optional[str] = None, 
                 file_path: Optional[str] = None):
        super().__init__(message, error_code="MEDIA_PROCESSING_ERROR")
        self.media_type = media_type
        self.file_path = file_path
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert media processing error to dictionary"""
        result = super().to_dict()
        result.update({
            'media_type': self.media_type,
            'file_path': self.file_path
        })
        return result


class NetworkError(LimorShakedError):
    """Network related errors"""
    
    def __init__(self, message: str, url: Optional[str] = None, 
                 status_code: Optional[int] = None):
        super().__init__(message, error_code="NETWORK_ERROR")
        self.url = url
        self.status_code = status_code
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert network error to dictionary"""
        result = super().to_dict()
        result.update({
            'url': self.url,
            'status_code': self.status_code
        })
        return result


class ImportError(LimorShakedError):
    """Data import errors"""
    
    def __init__(self, message: str, source: Optional[str] = None, 
                 record_count: Optional[int] = None):
        super().__init__(message, error_code="IMPORT_ERROR")
        self.source = source
        self.record_count = record_count
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert import error to dictionary"""
        result = super().to_dict()
        result.update({
            'source': self.source,
            'record_count': self.record_count
        })
        return result


class AuthenticationError(LimorShakedError):
    """Authentication related errors"""
    pass


class AuthorizationError(LimorShakedError):
    """Authorization related errors"""
    pass


class RateLimitError(LimorShakedError):
    """Rate limiting errors"""
    
    def __init__(self, message: str, retry_after: Optional[int] = None):
        super().__init__(message, error_code="RATE_LIMIT_ERROR")
        self.retry_after = retry_after
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert rate limit error to dictionary"""
        result = super().to_dict()
        result.update({
            'retry_after': self.retry_after
        })
        return result


class BusinessLogicError(LimorShakedError):
    """Business logic related errors"""
    pass


class ExternalServiceError(LimorShakedError):
    """External service errors"""
    
    def __init__(self, message: str, service_name: Optional[str] = None, 
                 service_url: Optional[str] = None):
        super().__init__(message, error_code="EXTERNAL_SERVICE_ERROR")
        self.service_name = service_name
        self.service_url = service_url
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert external service error to dictionary"""
        result = super().to_dict()
        result.update({
            'service_name': self.service_name,
            'service_url': self.service_url
        })
        return result


class ErrorHandler:
    """Centralized error handling utility"""
    
    @staticmethod
    def handle_exception(exception: Exception, context: Optional[str] = None) -> Dict[str, Any]:
        """
        Handle any exception and return structured error information
        
        Args:
            exception: The exception to handle
            context: Additional context about where the error occurred
            
        Returns:
            Dictionary with error information
        """
        if isinstance(exception, LimorShakedError):
            error_info = exception.to_dict()
        else:
            error_info = {
                'error_type': exception.__class__.__name__,
                'message': str(exception),
                'error_code': 'UNKNOWN_ERROR',
                'details': {},
                'timestamp': datetime.now().isoformat()
            }
        
        if context:
            error_info['context'] = context
        
        return error_info
    
    @staticmethod
    def log_error(exception: Exception, logger, context: Optional[str] = None):
        """
        Log an exception with proper formatting
        
        Args:
            exception: The exception to log
            logger: Logger instance
            context: Additional context about where the error occurred
        """
        error_info = ErrorHandler.handle_exception(exception, context)
        
        if isinstance(exception, LimorShakedError):
            logger.error(f"{error_info['error_type']}: {error_info['message']}")
        else:
            logger.error(f"Unexpected error: {error_info['message']}")
        
        if error_info.get('details'):
            logger.debug(f"Error details: {error_info['details']}")
        
        if context:
            logger.debug(f"Error context: {context}")


def safe_execute(func, *args, **kwargs):
    """
    Safely execute a function with error handling
    
    Args:
        func: Function to execute
        *args: Function arguments
        **kwargs: Function keyword arguments
        
    Returns:
        Tuple of (result, error_info)
    """
    try:
        result = func(*args, **kwargs)
        return result, None
    except Exception as e:
        error_info = ErrorHandler.handle_exception(e, f"Function: {func.__name__}")
        return None, error_info


def retry_on_exception(max_retries: int = 3, delay: float = 1.0, 
                      exceptions: tuple = (Exception,)):
    """
    Decorator to retry function on specific exceptions
    
    Args:
        max_retries: Maximum number of retries
        delay: Delay between retries in seconds
        exceptions: Tuple of exceptions to retry on
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    if attempt < max_retries:
                        import time
                        time.sleep(delay * (2 ** attempt))  # Exponential backoff
                    else:
                        raise last_exception
            
            return None
        return wrapper
    return decorator


def validate_required_fields(data: Dict[str, Any], required_fields: List[str]) -> None:
    """
    Validate that required fields are present in data
    
    Args:
        data: Data dictionary to validate
        required_fields: List of required field names
        
    Raises:
        ValidationError: If any required fields are missing
    """
    missing_fields = [field for field in required_fields if field not in data or not data[field]]
    
    if missing_fields:
        raise ValidationError(
            f"Missing required fields: {', '.join(missing_fields)}",
            errors=missing_fields
        )


def validate_field_type(data: Dict[str, Any], field: str, expected_type: type) -> None:
    """
    Validate that a field has the expected type
    
    Args:
        data: Data dictionary to validate
        field: Field name to validate
        expected_type: Expected type for the field
        
    Raises:
        ValidationError: If field type doesn't match
    """
    if field not in data:
        return
    
    if not isinstance(data[field], expected_type):
        raise ValidationError(
            f"Field '{field}' must be of type {expected_type.__name__}, got {type(data[field]).__name__}",
            field=field,
            value=data[field]
        )


def validate_string_length(data: Dict[str, Any], field: str, min_length: int = 0, 
                          max_length: Optional[int] = None) -> None:
    """
    Validate string field length
    
    Args:
        data: Data dictionary to validate
        field: Field name to validate
        min_length: Minimum length
        max_length: Maximum length
        
    Raises:
        ValidationError: If string length is invalid
    """
    if field not in data:
        return
    
    value = data[field]
    if not isinstance(value, str):
        raise ValidationError(
            f"Field '{field}' must be a string",
            field=field,
            value=value
        )
    
    length = len(value)
    if length < min_length:
        raise ValidationError(
            f"Field '{field}' must be at least {min_length} characters long",
            field=field,
            value=value
        )
    
    if max_length is not None and length > max_length:
        raise ValidationError(
            f"Field '{field}' must be no more than {max_length} characters long",
            field=field,
            value=value
        )
