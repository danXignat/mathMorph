from PySide6.QtWidgets import QMainWindow, QVBoxLayout, QWidget, QLabel, QLineEdit
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QTimer

import matplotlib
import matplotlib.pyplot as plt
import io

from core.polish import compute_postfix
from core.expression_tree import ExpressionTree
from utils.latex import to_latex

matplotlib.use('Agg')

def compute_derivative(expr: str) -> tuple[str, str]:
    """Compute the derivative of the given expression and return its LaTeX representation."""
    polish = compute_postfix(expr)
    function_tree = ExpressionTree.from_postfix(polish)
    deriv_tree = function_tree.differentiate("x")

    print(function_tree)
    print(deriv_tree)
    print(deriv_tree.to_postfix())

    function_latex = to_latex(function_tree)
    deriv_latex = to_latex(deriv_tree)

    return function_latex, deriv_latex

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Derivative calculator")
        self.resize(500, 900)
        
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.text_box = QLineEdit(self)
        self.text_box.setAlignment(Qt.AlignCenter)
        self.text_box.setPlaceholderText("Enter function")
        self.text_box.textChanged.connect(self._on_text_changed)

        self._debounce_timer = QTimer()
        self._debounce_timer.setSingleShot(True)
        self._debounce_timer.timeout.connect(self._process_formula)
        self._pending_text = ""

        self.main_layout = QVBoxLayout(self.central_widget)
        
        self.error_label = QLabel()
        self.error_label.setAlignment(Qt.AlignRight | Qt.AlignTop)
        self.error_label.setStyleSheet("color: #DC143C; font-size: 10px; padding: 5px;")
        self.main_layout.addWidget(self.error_label, alignment=Qt.AlignRight)
        
        self.main_layout.addWidget(self.text_box, alignment=Qt.AlignCenter)

        self.formula_label = QLabel()
        self.formula_label.setAlignment(Qt.AlignCenter)
        self.formula_label.setStyleSheet("background-color: #f5f5f5;")
        self.main_layout.addWidget(self.formula_label)

        self.derivative_label = QLabel()
        self.derivative_label.setAlignment(Qt.AlignCenter)
        self.derivative_label.setStyleSheet("background-color: #f5f5f5;")
        self.main_layout.addWidget(self.derivative_label)

    def _on_text_changed(self, text: str):
        """Called on every keystroke - debounces the actual processing."""
        self._pending_text = text
        self._debounce_timer.start(300)

    def _process_formula(self):
        """Process the formula after debounce delay."""
        self.formula_changed(self._pending_text)

    def formula_changed(self, text: str):
        if text == "":
            self.formula_label.clear()
            self.derivative_label.clear()
            self.error_label.clear()
            return

        try:
            formula, deriv = compute_derivative(text)    

            formula_pixmap = self.render_latex_to_pixmap(formula)        
            self.formula_label.setPixmap(formula_pixmap)
            self.formula_label.setStyleSheet("background-color: #f5f5f5;")

            deriv_pixmap = self.render_latex_to_pixmap(deriv)        
            self.derivative_label.setPixmap(deriv_pixmap)
            self.derivative_label.setStyleSheet("background-color: #f5f5f5;")
            
            self.error_label.clear()

        except Exception as e:
            self.error_label.setText(f"Error: {e}")
            print(f"Unexpected error: {e}")

    def render_latex_to_pixmap(self, latex_string):
        """Render LaTeX string to QPixmap using matplotlib"""
        buf = None
        fig = None
        
        try:
            fig = plt.figure(figsize=(10, 2), facecolor='#f5f5f5', dpi=150)
            
            fig.text(0.5, 0.5, latex_string, 
                    size=24, ha='center', va='center',
                    usetex=True) 
            
            ax = fig.add_subplot(111)
            ax.axis('off')
            
            buf = io.BytesIO()
            fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
            buf.seek(0)
            
            pixmap = QPixmap()
            pixmap.loadFromData(buf.read())
            
            return pixmap
        finally:
            if buf:
                buf.close()
            if fig:
                plt.close(fig)