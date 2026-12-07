
def calculate_brightness(img):
    # Write your code here
    if not img:
        return -1

    # Check row lengths
    row_length = len(img[0])
    for row in img:
        if len(row) != row_length:
            return -1

    total = 0
    count = 0

    # Validate pixels and compute sum
    for row in img:
        for pixel in row:
            if type(pixel) is not int:
                return -1

            if pixel < 0 or pixel > 255:
                return -1

            total += pixel
            count += 1

    return total / count

    

    
    
