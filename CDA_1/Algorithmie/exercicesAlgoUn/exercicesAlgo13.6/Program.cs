namespace exercicesAlgo13._6
{
    internal class Program
    {
        static void Main(string[] args)
        {

            char[] motComplet;
            char[] motPartiel;
            int essaies = 0;
            int nbLettres = 0;


            do
            {
                Console.WriteLine("Joueur 1, veuillez choisir un mot de 6 lettres minimum");
                string saisie = Console.ReadLine();
                motComplet = saisie.ToCharArray();

            } while (motComplet.Length < 6);

            //preparation du mot caché à afficher
            motPartiel = new char[motComplet.Length];

 
             motPartiel[0] = motComplet[0];
             motPartiel[motComplet.Length - 1] = motComplet[motComplet.Length - 1];
            

            for (int i = 1; i < motComplet.Length-1; i++)
            {       
                motPartiel[i] = '_';
            }

            Console.WriteLine(motPartiel);

            
            do
            {
                Console.WriteLine("Donnez une lettre");
                string lettre = Console.ReadLine();
                nbLettres = 0;
                for (int i = 0; i < motComplet.Length; i++)
                {
                    if (lettre[0] == motComplet[i])
                    {
                        motPartiel[i] = lettre[0];
                        nbLettres++;
                    }  
                }
                if (nbLettres == 0)
                {
                    essaies++;
                }
                Console.WriteLine(motPartiel);
                Console.WriteLine(essaies);

            } while (essaies < 6 && new string(motPartiel) != new string(motComplet));

            if (essaies >= 6)
            {
                Console.WriteLine("Game over pour joueur 2");
            }
            else
            {
                Console.WriteLine("Tu gagnes");
            }
        }
    }
}