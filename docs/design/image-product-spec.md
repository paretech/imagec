# Image Product Specification

## Overview

The `Image` class represents the primary output product of the imagec CLI tool. It provides a fluent interface for image processing operations with support for method chaining, tagging, and dry-run capabilities.

## Requirements

### Core Functionality

1. **Construction**
   - Direct construction from 2D numpy.ndarray
   - Alternative constructor `from_file()` using OpenCV for file loading
   - Support for common image formats (PNG, JPEG, TIFF, etc.)

2. **Processing Operations**
   - `rescale()` - Rescale image values to use the full range
   - `clip()` - Round and clip values to fit destination format
   - `cast()` - Cast to specific data types (uint8, uint16, float32, etc.)
   - `save()` - Save image to file

3. **Method Chaining**
   - All processing methods return `self` to enable chaining
   - Operations are applied sequentially
   - Final `save()` method executes the chain

4. **Tagging System**
   - Tags are accumulated during method chaining
   - Tags are separated by "_" in output filenames
   - Format: `{base_name}_{tag1}_{tag2}.{extension}`

5. **Dry-Run Mode**
   - Global or per-instance dry-run capability
   - Log operations without executing them
   - Return operation descriptions for CLI preview

## Class Interface

### Constructor and Factory Methods

```python
class Image:
    def __init__(self, data: np.ndarray, tag: Optional[str] = None)
    
    @classmethod
    def from_file(cls, filepath: str, tag: Optional[str] = None) -> 'Image'
```

### Processing Methods

```python
def rescale(self, tag: Optional[str] = None) -> 'Image'
def clip(self, min_val: Optional[float] = None, max_val: Optional[float] = None, tag: Optional[str] = None) -> 'Image'
def cast(self, dtype: Union[str, np.dtype], tag: Optional[str] = None) -> 'Image'
def save(self, filepath: Optional[str] = None, tag: Optional[str] = None) -> 'Image'
```

### Utility Methods

```python
def set_dry_run(self, enabled: bool) -> 'Image'
def get_operations_log(self) -> List[str]
def copy(self) -> 'Image'
```

### Properties

```python
@property
def data(self) -> np.ndarray
@property
def shape(self) -> Tuple[int, ...]
@property
def dtype(self) -> np.dtype
@property
def tags(self) -> List[str]
```

## Detailed Behavior

### Rescale Operation

- **Purpose**: Rescale image values to use the full available range
- **Behavior**: 
  - Calculate current min/max values
  - Scale linearly to [0, 1] for float types or [0, max_value] for integer types
  - Preserve relative differences between pixel values
- **Default tag**: "rescaled"

### Clip Operation

- **Purpose**: Constrain values to specified range and round to integers if needed
- **Parameters**:
  - `min_val`: Minimum value (default: 0 for integer types, 0.0 for float)
  - `max_val`: Maximum value (default: based on dtype - 255 for uint8, 1.0 for float)
- **Behavior**: 
  - Clamp values to [min_val, max_val]
  - Round to nearest integer for integer dtypes
- **Default tag**: "clipped"

### Cast Operation

- **Purpose**: Convert image data to specified numpy dtype
- **Parameters**:
  - `dtype`: Target numpy dtype (uint8, uint16, float32, etc.)
- **Behavior**:
  - Direct numpy casting with appropriate scaling if needed
  - Warning if data loss may occur
- **Default tag**: "{dtype}" (e.g., "uint8")

### Save Operation

- **Purpose**: Write image data to file
- **Parameters**:
  - `filepath`: Output path (optional - can auto-generate from input + tags)
- **Behavior**:
  - Use OpenCV for writing common formats
  - Auto-generate filename if not provided: `{input_base}_{tags}.{ext}`
  - Create output directories if they don't exist
- **Default tag**: None (terminal operation)

### Tagging System

- Tags are accumulated in order of operations
- Each method can optionally override its default tag
- Final filename format: `{base_name}_{tag1}_{tag2}_{tagN}.{extension}`
- Empty or None tags are skipped

**Example**:
```python
# Input: "image.png"
# Operations: from_file(tag="original") -> rescale() -> clip() -> cast("uint8")
# Output: "image_original_rescaled_clipped_uint8.png"
```

### Dry-Run Mode

- **Global dry-run**: Set via class method or module-level flag
- **Instance dry-run**: Set per Image instance
- **Behavior**: 
  - Log operations to internal list instead of executing
  - Return self for continued chaining
  - `get_operations_log()` returns list of operation descriptions
- **Integration**: CLI `--dry-run` flag sets global dry-run mode

## Error Handling

- **File I/O errors**: Raise `ImageIOError` with descriptive message
- **Invalid data types**: Raise `ValueError` with supported types
- **Invalid array shapes**: Raise `ValueError` for non-2D arrays
- **Missing files**: Raise `FileNotFoundError` with filepath

## Dependencies

- `numpy` - Core array operations
- `opencv-python` - Image I/O operations
- `pathlib` - Path manipulation
- `logging` - Operation logging

## Implementation Notes

1. **Memory efficiency**: Consider in-place operations where possible
2. **Type safety**: Use type hints throughout
3. **Logging**: Log all operations for debugging and dry-run
4. **Thread safety**: Not required for initial implementation
5. **Performance**: Optimize for common use cases (uint8 grayscale/RGB)

## Testing Requirements

1. **Unit tests** for each operation method
2. **Integration tests** for method chaining
3. **File I/O tests** with various formats
4. **Dry-run functionality tests**
5. **Error condition tests**
6. **Tagging system tests**

## Future Considerations

- **Batch operations**: Process multiple images
- **Additional operations**: rotate, resize, filter, etc.
- **Format-specific options**: JPEG quality, PNG compression
- **Metadata preservation**: EXIF data handling
- **Color space conversions**: RGB, HSV, LAB, etc.