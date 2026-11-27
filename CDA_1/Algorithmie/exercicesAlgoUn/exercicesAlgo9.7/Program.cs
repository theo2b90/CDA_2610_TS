namespace exercicesAlgo9._7
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int valeurJour;
            int valeurAnnee;
            double reste7;
            double resultat4;
            int valeurMois;
            Boolean bisextile;
            int mois = 0;
            Console.WriteLine("Renseigner le jour de la date");
            valeurJour = int.Parse(Console.ReadLine());
            Console.WriteLine("Renseigner le mois de la date");
            valeurMois = int.Parse(Console.ReadLine());
            Console.WriteLine("Renseigner les deux derniers numéros de l'année");
            valeurAnnee = int.Parse(Console.ReadLine());

            bisextile = valeurAnnee % 4 == 0;
            resultat4 = valeurAnnee / 4;

            if (valeurMois == 1 || valeurMois == 10) { mois = 1; }
            else if (valeurMois == 2 || valeurMois == 3 || valeurMois == 11) { mois = 4; }
            else if (valeurMois == 4 || valeurMois == 7) { mois = 0; }
            else if (valeurMois == 9 || valeurMois == 12) { mois = 6; }
            else if (valeurMois == 5) { mois = 2; }
            else if (valeurMois == 6) { mois = 5; }
            else if (valeurMois == 8) { mois = 3; };

            if (valeurMois == 1 && bisextile) { mois = 0; };
            if (valeurMois == 2 && bisextile) { mois = 3; };

            reste7 = (valeurAnnee + resultat4 + mois + valeurJour) % 7;

            Console.WriteLine($"{valeurAnnee} et {valeurJour} et {mois} et {resultat4}");
            Console.WriteLine(reste7);
            if (reste7 == 1) { Console.WriteLine("C'est Dimanche "); }
            else if (reste7 == 2) { Console.WriteLine("C'est lundi"); }
            else if (reste7 == 3) { Console.WriteLine("C'est Mardi"); }
            else if (reste7 == 4) { Console.WriteLine("C'est Mercredi"); }
            else if (reste7 == 5) { Console.WriteLine("C'est Jeudi"); }
            else if (reste7 == 6) { Console.WriteLine("C'est Vendredi"); }
            else if (reste7 == 0) { Console.WriteLine("C'est Samedi"); }
        }
    }
}
