namespace exercicesAlgo14
{
    internal class Program
    {
        static void InversContenu(ref int var1, ref int var2)
        {
            int var3 = var1;
            var1 = var2;
            var2 = var3;
        }

        static double calculeMoyenne(double noteA, double noteB)
        {

            double result;

            return result = (noteA + noteB) / 2;
        }

        static void CalculeTriangle(double cote1, double cote2, double cote3, ref double perimetre, ref double aire)
        {
            perimetre = cote1 + cote2 + cote3;
            double demiPerimetre = perimetre / 2;
            aire = Math.Sqrt(demiPerimetre * (demiPerimetre - cote1) * (demiPerimetre - cote2) * (demiPerimetre - cote3));

        }

        static void anneeBisextileOuNon(int annee)
        {
            Console.WriteLine("Donnez l'année");
            annee = int.Parse(Console.ReadLine());

            if ((annee % 4 != 0) || (annee % 4 == 0 && annee % 100 == 0 && annee % 400 != 0))
            {
                Console.WriteLine("Annee non bisextile");
            }
            else
            {
                Console.WriteLine("Annee bisextile");
            }
        }

        static void anneeSemaine(int valeurJour, int valeurMois, int valeurAnnee)
        {
            double reste7;
            double resultat4;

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

       static void palindromeInverse(ref string palindrome)
        {

            string phraseNiPointNiEspace;
            string gaucheDroite = "";
            string droiteGauche = "";

            Console.WriteLine("Saisir le palindrome");
            palindrome = Console.ReadLine();

            if (palindrome.Length == 0)
            {
                Console.WriteLine("Phrase vide");
            }
            else if (palindrome.Length == 1 && palindrome == ".")
            {
                Console.WriteLine("Chaine vide");
            }
            else
            {
                for (int i = 0; i <= palindrome.Length - 1; i++)
                {
                    if (palindrome[i] != ' ' && palindrome[i] != '.')
                    {
                        gaucheDroite += palindrome[i];
                    }
                }

                for (int i = palindrome.Length - 1; i >= 0; i--)
                {

                    droiteGauche += palindrome[i];

                }
            }
            Console.WriteLine(droiteGauche);

        }

        static void Main(string[] args)
        {

            int var1 = 1;
            int var2 = 2;

            InversContenu(ref var1, ref var2);

            Console.WriteLine(var1 + " " + var2);

            //____________________________________________________//
        
            double perimetre = 0;
            double aire = 0;

            CalculeTriangle(1,2,3, ref perimetre, ref aire);
            Console.WriteLine(perimetre);

            ////____________________________________________________/

         
            anneeBisextileOuNon(0);


            ////____________________________________________________//

          

            anneeSemaine(7, 11, 1990);

            //____________________________________________________//


            string palindrome = " ";
            palindromeInverse(ref palindrome);








        }
    }
}
