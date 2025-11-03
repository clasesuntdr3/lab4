from kivy.app import App
from kivy.properties import StringProperty, NumericProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.animation import Animation
from kivy.clock import Clock
import math
import sys
import os

# Agregar el directorio padre al path para importar utils
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from utils.operations import BasicOperations, ComplexOperations


class CalculatorRoot(BoxLayout):
    result_text = StringProperty("Calculadora lista. Ingrese valores.")
    result_color = NumericProperty(1)
    angle_mode = StringProperty("rad")  # "rad" o "deg"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.last_operation = None

    def toggle_angle_mode(self):
        """Alterna entre radianes y grados"""
        if self.angle_mode == "rad":
            self.angle_mode = "deg"
            self.result_text = "Modo: GRADOS"
        else:
            self.angle_mode = "rad"
            self.result_text = "Modo: RADIANES"
        self.result_color = 1

    def animate_result(self, success=True):
        """Anima el resultado con color según éxito o error"""
        result_label = self.ids.result_label
        if success:
            anim = Animation(opacity=0.3, duration=0.15) + Animation(opacity=1, duration=0.15)
        else:
            anim = (Animation(pos_hint={'center_x': 0.48}, duration=0.05) + 
                   Animation(pos_hint={'center_x': 0.52}, duration=0.05) + 
                   Animation(pos_hint={'center_x': 0.5}, duration=0.05))
        anim.start(result_label)

    def insert_constant(self, constant: str) -> None:
        """Inserta símbolo de constante en el campo A para que sea visible"""
        const_symbols = {"pi": "π", "e": "e", "phi": "φ"}
        
        if constant in const_symbols:
            symbol = const_symbols[constant]
            current_text = self.ids.real_a.text.strip()
            
            # Si hay un número, multiplicar (agregar símbolo)
            if current_text and current_text not in ["0", "0.0"]:
                self.ids.real_a.text = f"{current_text}*{symbol}"
            else:
                # Si está vacío, solo insertar el símbolo
                self.ids.real_a.text = symbol
            
            self.result_text = f"Símbolo {symbol} insertado"
            self.result_color = 1

    def calculate_scientific(self, operation: str) -> None:
        try:
            # Reemplazar símbolos por valores antes de evaluar
            text_value = self.ids.real_a.text.replace("π", str(math.pi))
            text_value = text_value.replace("φ", str((1 + math.sqrt(5)) / 2))
            text_value = text_value.replace("e", str(math.e))
            
            # Evaluar expresión matemática
            value = eval(text_value) if text_value else 0
            
            # Convertir a radianes si está en modo grados
            if self.angle_mode == "deg" and operation in ["sin", "cos", "tan"]:
                value_rad = math.radians(value)
            else:
                value_rad = value
            
            dispatcher = {
                "sin": lambda x: math.sin(value_rad if operation == "sin" else x),
                "cos": lambda x: math.cos(value_rad if operation == "cos" else x),
                "tan": lambda x: math.tan(value_rad if operation == "tan" else x),
                "asin": lambda x: math.degrees(math.asin(x)) if self.angle_mode == "deg" else math.asin(x),
                "acos": lambda x: math.degrees(math.acos(x)) if self.angle_mode == "deg" else math.acos(x),
                "atan": lambda x: math.degrees(math.atan(x)) if self.angle_mode == "deg" else math.atan(x),
                "log": math.log10,
                "ln": math.log,
                "sqrt": math.sqrt,
                "exp": math.exp,
                "abs": abs,
                "ceil": math.ceil,
                "floor": math.floor,
            }
            result = dispatcher[operation](value)
            
            if abs(result) < 1e-10:
                result = 0
            formatted = f"{result:.8f}".rstrip('0').rstrip('.')
            
            mode_str = f" ({self.angle_mode})" if operation in ["sin", "cos", "tan", "asin", "acos", "atan"] else ""
            self.result_text = f"{operation}({self.ids.real_a.text}) = {formatted}{mode_str}"
            self.result_color = 1
            self.animate_result(success=True)
        except (ValueError, SyntaxError, NameError) as e:
            self.result_text = f"Error: Expresión inválida"
            self.result_color = 0
            self.animate_result(success=False)
        except Exception as e:
            self.result_text = f"Error: Valor fuera de dominio"
            self.result_color = 0
            self.animate_result(success=False)

    def calculate_real(self, operation: str) -> None:
        try:
            # Reemplazar símbolos por valores
            text_a = self.ids.real_a.text.replace("π", str(math.pi))
            text_a = text_a.replace("φ", str((1 + math.sqrt(5)) / 2))
            text_a = text_a.replace("e", str(math.e))
            
            text_b = self.ids.real_b.text.replace("π", str(math.pi))
            text_b = text_b.replace("φ", str((1 + math.sqrt(5)) / 2))
            text_b = text_b.replace("e", str(math.e))
            
            first = eval(text_a) if text_a else 0
            second = eval(text_b) if text_b else 0
            
            dispatcher = {
                "add": BasicOperations.add,
                "sub": BasicOperations.subtract,
                "mul": BasicOperations.multiply,
                "div": BasicOperations.divide,
                "pow": BasicOperations.power,
                "root": BasicOperations.root,
            }
            result = dispatcher[operation](first, second)
            
            # Formatear resultado de manera inteligente
            if abs(result) < 1e-10:
                result = 0
            formatted = f"{result:.8f}".rstrip('0').rstrip('.')
            
            self.result_text = f"Resultado: {formatted}"
            self.result_color = 1
            self.animate_result(success=True)
            self.last_operation = f"{self.ids.real_a.text} {operation} {self.ids.real_b.text} = {formatted}"
        except (ValueError, SyntaxError, NameError):
            self.result_text = "Error: Expresión inválida"
            self.result_color = 0
            self.animate_result(success=False)
        except ZeroDivisionError:
            self.result_text = "Error: División por cero"
            self.result_color = 0
            self.animate_result(success=False)
        except Exception as e:
            self.result_text = f"Error: {str(e)}"
            self.result_color = 0
            self.animate_result(success=False)

    def calculate_complex(self, operation: str) -> None:
        try:
            a_real = float(self.ids.complex_a_real.text or 0)
            a_imag = float(self.ids.complex_a_imag.text or 0)
            b_real = float(self.ids.complex_b_real.text or 0)
            b_imag = float(self.ids.complex_b_imag.text or 0)
            first = complex(a_real, a_imag)
            second = complex(b_real, b_imag)
            
            if operation == "mod_a":
                result = abs(first)
                self.result_text = f"Modulo |A| = {result:.6f}"
                self.result_color = 1
                self.animate_result(success=True)
                return
            elif operation == "mod_b":
                result = abs(second)
                self.result_text = f"Modulo |B| = {result:.6f}"
                self.result_color = 1
                self.animate_result(success=True)
                return
            elif operation == "conj_a":
                result = first.conjugate()
                sign = "+" if result.imag >= 0 else ""
                self.result_text = f"Conjugado A = {result.real:.4f} {sign} {result.imag:.4f}i"
                self.result_color = 1
                self.animate_result(success=True)
                return
            elif operation == "conj_b":
                result = second.conjugate()
                sign = "+" if result.imag >= 0 else ""
                self.result_text = f"Conjugado B = {result.real:.4f} {sign} {result.imag:.4f}i"
                self.result_color = 1
                self.animate_result(success=True)
                return
            elif operation == "polar_a":
                mod = abs(first)
                arg = math.atan2(first.imag, first.real)
                self.result_text = f"A polar: r={mod:.4f}, theta={math.degrees(arg):.2f}°"
                self.result_color = 1
                self.animate_result(success=True)
                return
            elif operation == "polar_b":
                mod = abs(second)
                arg = math.atan2(second.imag, second.real)
                self.result_text = f"B polar: r={mod:.4f}, theta={math.degrees(arg):.2f}°"
                self.result_color = 1
                self.animate_result(success=True)
                return
            
            dispatcher = {
                "add": ComplexOperations.add,
                "sub": ComplexOperations.subtract,
                "mul": ComplexOperations.multiply,
                "div": lambda a, b: a / b,
            }
            result = dispatcher[operation](first, second)
            sign = "+" if result.imag >= 0 else ""
            self.result_text = f"Resultado: {result.real:.4f} {sign} {result.imag:.4f}i"
            self.result_color = 1
            self.animate_result(success=True)
        except ValueError:
            self.result_text = "Error: Ingrese componentes validas"
            self.result_color = 0
            self.animate_result(success=False)
        except ZeroDivisionError:
            self.result_text = "Error: Division por cero"
            self.result_color = 0
            self.animate_result(success=False)
        except Exception as e:
            self.result_text = f"Error: Operacion invalida"
            self.result_color = 0
            self.animate_result(success=False)

    def clear_all(self):
        self.ids.real_a.text = ""
        self.ids.real_b.text = ""
        self.ids.complex_a_real.text = ""
        self.ids.complex_a_imag.text = ""
        self.ids.complex_b_real.text = ""
        self.ids.complex_b_imag.text = ""
        self.result_text = "Campos limpiados"
        self.result_color = 1
        Clock.schedule_once(lambda dt: setattr(self, 'result_text', 'Calculadora lista. Ingrese valores.'), 1.5)

    def show_history(self):
        """Muestra el último cálculo realizado"""
        if self.last_operation:
            self.result_text = f"Último: {self.last_operation}"
        else:
            self.result_text = "Sin historial aún"


class SmartCalcApp(App):
    def build(self):
        return CalculatorRoot()


if __name__ == "__main__":
    SmartCalcApp().run()
