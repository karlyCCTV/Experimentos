public class Jugador {
    //0 es blanco, 1 es negro
    private int color;

    private Pieza iTorre;
    private Pieza iCaballo;
    private Pieza iAlfil;
    private Pieza reina;
    private Pieza rey;
    private Pieza dTorre;
    private Pieza dCaballo;
    private Pieza dAlfil;

    private Pieza aPeon;
    private Pieza bPeon;
    private Pieza cPeon;
    private Pieza dPeon;
    private Pieza ePeon;
    private Pieza fPeon;
    private Pieza gPeon;
    private Pieza hPeon;

    public Jugador (int color) {
        int fC;
        int sC;
        if (color == 0) {
            fC = 1;
            sC = 2;
        } else {
            fC = 8;
            sC  = 7;
        }
        iTorre = new Pieza('R',color,1,fC);
        iCaballo = new Pieza('N',color,2,fC);
        iAlfil = new Pieza('B',color,3,fC);
        reina = new Pieza('Q',color,4,fC);
        rey = new Pieza('K',color,5,fC);
        dAlfil = new Pieza('B',color,6,fC);
        dCaballo = new Pieza('N',color,7,fC);
        dTorre = new Pieza('R',color,8,fC);

        aPeon = new Pieza('P',color,1,sC);
        bPeon = new Pieza('P',color,2,sC);
        cPeon = new Pieza('P',color,3,sC);
        dPeon = new Pieza('P',color,4,sC);
        ePeon = new Pieza('P',color,5,sC);
        fPeon = new Pieza('P',color,6,sC);
        gPeon = new Pieza('P',color,7,sC);
        hPeon = new Pieza('P',color,8,sC);
    }
}
