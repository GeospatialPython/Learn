"""
Test infrastructure validation.

This module contains tests to verify that the testing infrastructure is properly set up.
"""

import os
import sys
import tempfile
from pathlib import Path
import pytest


class TestInfrastructureValidation:
    """Test class to validate testing infrastructure setup."""
    
    def test_pytest_is_working(self):
        """Test that pytest is working correctly."""
        assert True
    
    def test_python_version(self):
        """Test that Python version is appropriate."""
        assert sys.version_info >= (3, 8)
    
    def test_temp_dir_fixture(self, temp_dir):
        """Test that temp_dir fixture works."""
        assert isinstance(temp_dir, Path)
        assert temp_dir.exists()
        assert temp_dir.is_dir()
    
    def test_temp_file_fixture(self, temp_file):
        """Test that temp_file fixture works."""
        assert isinstance(temp_file, Path)
        assert temp_file.exists()
        assert temp_file.is_file()
        assert temp_file.read_text() == "test content"
    
    def test_sample_geojson_fixture(self, sample_geojson_data):
        """Test that sample_geojson_data fixture works."""
        assert isinstance(sample_geojson_data, dict)
        assert "type" in sample_geojson_data
        assert "features" in sample_geojson_data
        assert sample_geojson_data["type"] == "FeatureCollection"
    
    def test_sample_csv_fixture(self, sample_csv_data):
        """Test that sample_csv_data fixture works."""
        assert isinstance(sample_csv_data, str)
        assert "name,lat,lon,value" in sample_csv_data
        assert "Point1" in sample_csv_data
    
    def test_mock_logger_fixture(self, mock_logger):
        """Test that mock_logger fixture works."""
        mock_logger.info("test message")
        mock_logger.info.assert_called_with("test message")
    
    def test_sample_coordinates_fixture(self, sample_coordinates):
        """Test that sample_coordinates fixture works."""
        assert isinstance(sample_coordinates, list)
        assert len(sample_coordinates) > 0
        assert isinstance(sample_coordinates[0], tuple)
        assert len(sample_coordinates[0]) == 2
    
    def test_mock_config_fixture(self, mock_config):
        """Test that mock_config fixture works."""
        assert hasattr(mock_config, 'input_file')
        assert hasattr(mock_config, 'output_file')
        assert mock_config.input_file == "test_input.shp"
    
    @pytest.mark.unit
    def test_unit_marker(self):
        """Test that unit marker works."""
        assert True
    
    @pytest.mark.integration
    def test_integration_marker(self):
        """Test that integration marker works."""
        assert True
    
    @pytest.mark.slow
    def test_slow_marker(self):
        """Test that slow marker works."""
        assert True
    
    def test_parametrized_test(self, sample_coordinates):
        """Test parametrized functionality."""
        for coord in sample_coordinates:
            assert len(coord) == 2
            assert isinstance(coord[0], (int, float))
            assert isinstance(coord[1], (int, float))


class TestMockingFunctionality:
    """Test mocking functionality."""
    
    def test_mock_functionality(self, mocker):
        """Test that pytest-mock is working."""
        mock_func = mocker.Mock()
        mock_func.return_value = "test"
        
        result = mock_func()
        assert result == "test"
        mock_func.assert_called_once()
    
    def test_patch_functionality(self, mocker):
        """Test that patching works."""
        mock_exists = mocker.patch('os.path.exists')
        mock_exists.return_value = True
        assert os.path.exists("fake_path") is True
        mock_exists.assert_called_once_with("fake_path")


def test_simple_function():
    """Simple test function to verify basic pytest functionality."""
    assert 1 + 1 == 2


def test_string_operations():
    """Test string operations."""
    test_string = "Hello World"
    assert test_string.lower() == "hello world"
    assert test_string.upper() == "HELLO WORLD"
    assert len(test_string) == 11


def test_list_operations():
    """Test list operations."""
    test_list = [1, 2, 3, 4, 5]
    assert len(test_list) == 5
    assert sum(test_list) == 15
    assert max(test_list) == 5
    assert min(test_list) == 1


def test_dict_operations():
    """Test dictionary operations."""
    test_dict = {"a": 1, "b": 2, "c": 3}
    assert len(test_dict) == 3
    assert test_dict["a"] == 1
    assert "d" not in test_dict
    assert list(test_dict.keys()) == ["a", "b", "c"]


@pytest.mark.parametrize("input_value,expected", [
    (1, 2),
    (2, 4),
    (3, 6),
    (4, 8),
])
def test_parametrized_double(input_value, expected):
    """Test parametrized functionality."""
    assert input_value * 2 == expected


def test_exception_handling():
    """Test exception handling."""
    with pytest.raises(ValueError):
        int("not a number")
    
    with pytest.raises(KeyError):
        test_dict = {"a": 1}
        _ = test_dict["b"]


class TestFileOperations:
    """Test file operations using fixtures."""
    
    def test_file_creation(self, temp_dir):
        """Test file creation in temp directory."""
        test_file = temp_dir / "created_file.txt"
        test_file.write_text("Hello, World!")
        
        assert test_file.exists()
        assert test_file.read_text() == "Hello, World!"
    
    def test_directory_operations(self, temp_dir):
        """Test directory operations."""
        sub_dir = temp_dir / "subdir"
        sub_dir.mkdir()
        
        assert sub_dir.exists()
        assert sub_dir.is_dir()
        
        # Create a file in subdirectory
        sub_file = sub_dir / "file.txt"
        sub_file.write_text("content")
        
        assert sub_file.exists()
        assert len(list(sub_dir.iterdir())) == 1