import cv2
import numpy as np

def process_image_and_generate_gcode(image_path, output_gcode_file):
    
    try:
       
        image = cv2.imread(image_path)
        if image is None:
            print(f"Error: No se pudo cargar la imagen desde la ruta: {image_path}")
            return
            
        # escala de grises
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        

        _, binary_image = cv2.threshold(gray_image, 128, 255, cv2.THRESH_BINARY_INV)
        
        
        contours, _ = cv2.findContours(binary_image, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        print(f"Se han encontrado {len(contours)} contornos en la imagen.")
        
       
        with open(output_gcode_file, 'w') as gcode_file:
            
            # --- Configuración inicial del G-code ---
            gcode_file.write("G90\n")
            gcode_file.write("G21\n") 
            gcode_file.write("M5\n") 
            gcode_file.write("G00 X0 Y0\n") 
            
            # --- Generación del G-code a partir de los contornos ---
            for contour in contours:
                
                if len(contour) > 0:
                    
                    
                    x_start, y_start = contour[0][0]
                    gcode_file.write(f"G00 X{x_start} Y{y_start}\n")
                    
                    
                    gcode_file.write("M3 S100\n") 
                    
                    
                    for point in contour:
                        x, y = point[0]
                        gcode_file.write(f"G01 X{x} Y{y}\n")
                        
                    
                    gcode_file.write("M5\n") 
            
            print(f"G-code generado con éxito en el archivo '{output_gcode_file}'")

    except Exception as e:
        print(f"Ocurrió un error: {e}")

# --- Bloque principal que ejecuta el programa ---
if __name__ == "__main__":
    
    input_image_path = 'dibujo_a_robot.png' 
    
    
    output_gcode_path = 'dibujo.gcode'
    
    
    process_image_and_generate_gcode(input_image_path, output_gcode_path)
    
    
    print(f"\nContenido del archivo '{output_gcode_path}':")
    with open(output_gcode_path, 'r') as f:
        print(f.read())