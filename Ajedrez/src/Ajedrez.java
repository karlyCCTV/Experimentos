import java.util.Scanner;
public class Ajedrez {
    //white chess king	♔	U+2654	&#9812;	&#x2654;
    //white chess queen	♕	U+2655	&#9813;	&#x2655;
    //white chess rook	♖	U+2656	&#9814;	&#x2656;
    //white chess bishop	♗	U+2657	&#9815;	&#x2657;
    //white chess knight	♘	U+2658	&#9816;	&#x2658;
    //white chess pawn	♙	U+2659	&#9817;	&#x2659;
    //black chess king	♚	U+265A	&#9818;	&#x265A;
    //black chess queen	♛	U+265B	&#9819;	&#x265B;
    //black chess rook	♜	U+265C	&#9820;	&#x265C;
    //black chess bishop	♝	U+265D	&#9821;	&#x265D;
    //black chess knight	♞	U+265E	&#9822;	&#x265E;
    //black chess pawn	♟︎	U+265F	&#9823;	&#x265F;

    public static void main(String[] args) {
        Jugador blanco = new Jugador(0);
        Jugador negro = new Jugador(1);

        make_ui();
        Scanner scanner = new Scanner(System.in);
        System.out.println("Introduce la pieza que quieras mover");
    }

    public static void make_ui() {
        int count = 0;
        for(int row = 0; row <9; row++){
            for(int col = 0; col <  8; col++) {
                if (col==0){
                    System.out.print(row + "\t");
                }
                if (Globals.pieces[row][col] == null) {
                    System.out.print("▫\t");
                }else {
                    System.out.print(Globals.pieces[row][col]);
                }
            }
            System.out.println();
        }
    }
}
