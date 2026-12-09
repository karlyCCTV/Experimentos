public class Pieza {
    private char tipo;
    private int color;
    private int x;
    private int y;
    //0 es blanco, 1 es negro
    public Pieza(char tipo, int color, int x, int y) {
        char.tipo = tipo;
        this.color = color;
        this.x = x;
        this.y = y;
    }

    public char getTipo() {
        return tipo;
    }

    public void setTipo(char tipo) {
        this.tipo = tipo;
    }

    public int getColor() {
        return color;
    }

    public void setColor(int color) {
        this.color = color;
    }

    public int getX() {
        return x;
    }

    public void setX(int x) {
        this.x = x;
    }

    public int getY() {
        return y;
    }

    public void setY(int y) {
        this.y = y;
    }

    public void movimiento() {
        if (this.tipo == 'P') {

        }
    }
}
