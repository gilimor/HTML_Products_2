"""
Unit tests for utils.validators module.
"""

import pytest
from utils.validators import Validators
from utils.exceptions import ValidationError


class TestValidators:
    """Test cases for Validators class."""
    
    def test_is_valid_email(self):
        """Test email validation."""
        # Valid emails
        assert Validators.is_valid_email("test@example.com") is True
        assert Validators.is_valid_email("user.name@domain.co.uk") is True
        assert Validators.is_valid_email("test+tag@example.org") is True
        
        # Invalid emails
        assert Validators.is_valid_email("invalid-email") is False
        assert Validators.is_valid_email("@example.com") is False
        assert Validators.is_valid_email("test@") is False
        assert Validators.is_valid_email("") is False
        assert Validators.is_valid_email(None) is False
    
    def test_is_valid_url(self):
        """Test URL validation."""
        # Valid URLs
        assert Validators.is_valid_url("https://example.com") is True
        assert Validators.is_valid_url("http://www.example.com/path") is True
        assert Validators.is_valid_url("https://subdomain.example.com:8080/path?query=value") is True
        
        # Invalid URLs
        assert Validators.is_valid_url("not-a-url") is False
        assert Validators.is_valid_url("ftp://example.com") is False  # Only HTTP/HTTPS allowed
        assert Validators.is_valid_url("") is False
        assert Validators.is_valid_url(None) is False
    
    def test_is_valid_post_id(self):
        """Test post ID validation."""
        # Valid post IDs
        assert Validators.is_valid_post_id("post_123") is True
        assert Validators.is_valid_post_id("1234567890") is True
        assert Validators.is_valid_post_id("post-123-abc") is True
        
        # Invalid post IDs
        assert Validators.is_valid_post_id("") is False
        assert Validators.is_valid_post_id("a" * 256) is False  # Too long
        assert Validators.is_valid_post_id(None) is False
    
    def test_is_valid_timestamp(self):
        """Test timestamp validation."""
        # Valid timestamps
        assert Validators.is_valid_timestamp(1640995200) is True  # 2022-01-01
        assert Validators.is_valid_timestamp(0) is True  # Unix epoch
        assert Validators.is_valid_timestamp(2147483647) is True  # Max 32-bit timestamp
        
        # Invalid timestamps
        assert Validators.is_valid_timestamp(-1) is False
        assert Validators.is_valid_timestamp("1640995200") is False  # String
        assert Validators.is_valid_timestamp(None) is False
    
    def test_is_valid_file_path(self):
        """Test file path validation."""
        # Valid file paths
        assert Validators.is_valid_file_path("/path/to/file.jpg") is True
        assert Validators.is_valid_file_path("relative/path/file.png") is True
        assert Validators.is_valid_file_path("C:\\Windows\\file.txt") is True
        
        # Invalid file paths
        assert Validators.is_valid_file_path("") is False
        assert Validators.is_valid_file_path(None) is False
        assert Validators.is_valid_file_path("file_without_extension") is False
    
    def test_is_valid_tag(self):
        """Test tag validation."""
        # Valid tags
        assert Validators.is_valid_tag("python") is True
        assert Validators.is_valid_tag("web-development") is True
        assert Validators.is_valid_tag("tag123") is True
        
        # Invalid tags
        assert Validators.is_valid_tag("") is False
        assert Validators.is_valid_tag("a" * 51) is False  # Too long
        assert Validators.is_valid_tag("tag with spaces") is False
        assert Validators.is_valid_tag("tag@with#special") is False
        assert Validators.is_valid_tag(None) is False
    
    def test_is_valid_category(self):
        """Test category validation."""
        # Valid categories
        assert Validators.is_valid_category("technology") is True
        assert Validators.is_valid_category("lifestyle") is True
        assert Validators.is_valid_category("general") is True
        
        # Invalid categories
        assert Validators.is_valid_category("") is False
        assert Validators.is_valid_category("a" * 51) is False  # Too long
        assert Validators.is_valid_category("category with spaces") is False
        assert Validators.is_valid_category(None) is False
    
    def test_validate_post_data(self, sample_post_data):
        """Test post data validation."""
        # Valid post data should pass
        result = Validators.validate_post_data(sample_post_data)
        assert result is True
        
        # Test with missing required fields
        invalid_data = sample_post_data.copy()
        del invalid_data["post_id"]
        
        with pytest.raises(ValidationError) as exc_info:
            Validators.validate_post_data(invalid_data)
        
        assert "Missing required fields" in str(exc_info.value)
    
    def test_validate_post_data_invalid_types(self, sample_post_data):
        """Test post data validation with invalid types."""
        # Test with invalid timestamp type
        invalid_data = sample_post_data.copy()
        invalid_data["timestamp"] = "not_a_number"
        
        with pytest.raises(ValidationError) as exc_info:
            Validators.validate_post_data(invalid_data)
        
        assert "must be of type" in str(exc_info.value)
    
    def test_validate_post_data_invalid_values(self, sample_post_data):
        """Test post data validation with invalid values."""
        # Test with invalid post ID
        invalid_data = sample_post_data.copy()
        invalid_data["post_id"] = ""
        
        with pytest.raises(ValidationError) as exc_info:
            Validators.validate_post_data(invalid_data)
        
        assert "Invalid post ID" in str(exc_info.value)
    
    def test_validate_product_data(self, sample_product_data):
        """Test product data validation."""
        # Valid product data should pass
        result = Validators.validate_product_data(sample_product_data)
        assert result is True
        
        # Test with missing required fields
        invalid_data = sample_product_data.copy()
        del invalid_data["product_id"]
        
        with pytest.raises(ValidationError) as exc_info:
            Validators.validate_product_data(invalid_data)
        
        assert "Missing required fields" in str(exc_info.value)
    
    def test_validate_media_file_data(self, sample_media_data):
        """Test media file data validation."""
        # Valid media data should pass
        result = Validators.validate_media_file_data(sample_media_data)
        assert result is True
        
        # Test with missing required fields
        invalid_data = sample_media_data.copy()
        del invalid_data["file_id"]
        
        with pytest.raises(ValidationError) as exc_info:
            Validators.validate_media_file_data(invalid_data)
        
        assert "Missing required fields" in str(exc_info.value)
    
    def test_validate_config_data(self, test_config):
        """Test configuration data validation."""
        # Valid config should pass
        result = Validators.validate_config_data(test_config)
        assert result is True
        
        # Test with missing required sections
        invalid_config = {"server": {}}
        
        with pytest.raises(ValidationError) as exc_info:
            Validators.validate_config_data(invalid_config)
        
        assert "Missing required sections" in str(exc_info.value)
    
    def test_validate_post_data_typed(self, sample_post_data):
        """Test typed post data validation."""
        from utils.types import Result
        
        # Valid post data should return success result
        result = Validators.validate_post_data_typed(sample_post_data)
        assert isinstance(result, Result)
        assert result.is_ok() is True
        
        # Invalid post data should return error result
        invalid_data = sample_post_data.copy()
        del invalid_data["post_id"]
        
        result = Validators.validate_post_data_typed(invalid_data)
        assert isinstance(result, Result)
        assert result.is_err() is True
    
    def test_validate_product_data_typed(self, sample_product_data):
        """Test typed product data validation."""
        from utils.types import Result
        
        # Valid product data should return success result
        result = Validators.validate_product_data_typed(sample_product_data)
        assert isinstance(result, Result)
        assert result.is_ok() is True
        
        # Invalid product data should return error result
        invalid_data = sample_product_data.copy()
        del invalid_data["product_id"]
        
        result = Validators.validate_product_data_typed(invalid_data)
        assert isinstance(result, Result)
        assert result.is_err() is True
    
    def test_validate_media_file_data_typed(self, sample_media_data):
        """Test typed media file data validation."""
        from utils.types import Result
        
        # Valid media data should return success result
        result = Validators.validate_media_file_data_typed(sample_media_data)
        assert isinstance(result, Result)
        assert result.is_ok() is True
        
        # Invalid media data should return error result
        invalid_data = sample_media_data.copy()
        del invalid_data["file_id"]
        
        result = Validators.validate_media_file_data_typed(invalid_data)
        assert isinstance(result, Result)
        assert result.is_err() is True
    
    def test_validate_required_fields(self):
        """Test required fields validation."""
        data = {"field1": "value1", "field2": "value2", "field3": ""}
        required_fields = ["field1", "field2", "field3"]
        
        # Should pass with all fields present
        result = Validators._validate_post_required_fields(data, required_fields)
        assert result is True
        
        # Should fail with missing fields
        data_missing = {"field1": "value1"}
        
        with pytest.raises(ValidationError) as exc_info:
            Validators._validate_post_required_fields(data_missing, required_fields)
        
        assert "Missing required fields" in str(exc_info.value)
    
    def test_validate_field_types(self):
        """Test field type validation."""
        data = {
            "string_field": "test",
            "int_field": 123,
            "list_field": [1, 2, 3]
        }
        
        # Should pass with correct types
        result = Validators._validate_post_field_types(data)
        assert result is True
        
        # Should fail with incorrect types
        data_wrong_types = {
            "string_field": 123,  # Should be string
            "int_field": "not_a_number"  # Should be int
        }
        
        with pytest.raises(ValidationError) as exc_info:
            Validators._validate_post_field_types(data_wrong_types)
        
        assert "must be of type" in str(exc_info.value)
    
    def test_validate_field_values(self, sample_post_data):
        """Test field value validation."""
        # Should pass with valid values
        result = Validators._validate_post_field_values(sample_post_data)
        assert result is True
        
        # Should fail with invalid post ID
        invalid_data = sample_post_data.copy()
        invalid_data["post_id"] = ""
        
        with pytest.raises(ValidationError) as exc_info:
            Validators._validate_post_field_values(invalid_data)
        
        assert "Invalid post ID" in str(exc_info.value)
    
    def test_validation_error_details(self):
        """Test that ValidationError includes detailed error information."""
        try:
            Validators.validate_post_data({})
        except ValidationError as e:
            assert e.message is not None
            assert e.errors is not None
            assert len(e.errors) > 0
            assert e.field is None  # No specific field for missing required fields
            assert e.value is None
