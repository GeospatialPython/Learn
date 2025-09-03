"""
Shared pytest fixtures for the GIS Python tools project.

This module contains common fixtures that can be used across all test modules.
"""

import os
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, MagicMock
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file for testing."""
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("test content")
    yield temp_file_path


@pytest.fixture
def sample_geojson_data():
    """Sample GeoJSON data for testing."""
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": {
                    "name": "Test Point",
                    "id": 1
                },
                "geometry": {
                    "type": "Point",
                    "coordinates": [-87.0, 32.0]
                }
            }
        ]
    }


@pytest.fixture
def sample_csv_data():
    """Sample CSV data for testing."""
    return "name,lat,lon,value\nPoint1,32.0,-87.0,100\nPoint2,33.0,-88.0,200\n"


@pytest.fixture
def mock_file_system(monkeypatch, temp_dir):
    """Mock file system operations."""
    original_cwd = os.getcwd()
    monkeypatch.chdir(temp_dir)
    yield temp_dir
    monkeypatch.chdir(original_cwd)


@pytest.fixture
def mock_shapefile():
    """Mock shapefile object for testing."""
    mock_shp = Mock()
    mock_shp.shapes.return_value = []
    mock_shp.records.return_value = []
    mock_shp.fields = [['DeletionFlag', 'C', 1, 0], ['name', 'C', 50, 0]]
    return mock_shp


@pytest.fixture
def mock_logger():
    """Mock logger for testing."""
    return Mock()


@pytest.fixture
def sample_coordinates():
    """Sample coordinate data for testing."""
    return [
        (32.0, -87.0),
        (33.0, -88.0),
        (34.0, -89.0),
        (35.0, -90.0)
    ]


@pytest.fixture
def sample_polygon_coords():
    """Sample polygon coordinates for testing."""
    return [
        [
            [0, 0],
            [0, 10],
            [10, 10],
            [10, 0],
            [0, 0]
        ]
    ]


@pytest.fixture
def mock_config():
    """Mock configuration object."""
    config = Mock()
    config.input_file = "test_input.shp"
    config.output_file = "test_output.shp"
    config.field_name = "test_field"
    config.projection = "EPSG:4326"
    return config


@pytest.fixture
def clean_environment(monkeypatch):
    """Clean environment variables for testing."""
    env_vars_to_clean = [
        'GDAL_DATA',
        'PROJ_LIB',
        'GEOS_LIBRARY_PATH'
    ]
    
    for var in env_vars_to_clean:
        monkeypatch.delenv(var, raising=False)
    
    yield


@pytest.fixture
def mock_gdal_dataset():
    """Mock GDAL dataset for testing."""
    dataset = Mock()
    dataset.GetGeoTransform.return_value = [0.0, 1.0, 0.0, 0.0, 0.0, -1.0]
    dataset.GetProjection.return_value = 'GEOGCS["WGS 84",...'
    dataset.RasterXSize = 100
    dataset.RasterYSize = 100
    
    band = Mock()
    band.ReadAsArray.return_value = [[1, 2], [3, 4]]
    dataset.GetRasterBand.return_value = band
    
    return dataset


@pytest.fixture
def sample_raster_data():
    """Sample raster data array for testing."""
    import numpy as np
    return np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])


@pytest.fixture(autouse=True)
def reset_global_state():
    """Reset any global state before each test."""
    yield
    # Add any cleanup code here if needed


@pytest.fixture(scope="session")
def test_data_dir():
    """Directory containing test data files."""
    return Path(__file__).parent / "data"


class MockQgsApplication:
    """Mock QgsApplication for QGIS-related tests."""
    
    @staticmethod
    def setPrefixPath(path):
        pass
    
    @staticmethod
    def initQgis():
        pass
    
    @staticmethod
    def exitQgis():
        pass


@pytest.fixture
def mock_qgis():
    """Mock QGIS application for testing."""
    return MockQgsApplication()