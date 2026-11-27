using System;

namespace exercicesAlgo13._3
{
    internal class Program
    {
        static void Main(string[] args)
        {
            string texte;
            string alphabet = "abcdefghijklmnopqrstuvwxyz";
            int totalLetter = 0;
           

            Console.WriteLine("Saisir un texte d'un minimum de 120 carracteres");
            texte = Console.ReadLine();

            if (texte.Length-1 < 120)
            {
                do
                {
                    Console.WriteLine("Le texte n'est pas de 120 carractères ou plus, veuillez ressaisir un texte");
                    texte = Console.ReadLine();
                }
                while (texte.Length-1 < 120);

            }
            else
            {
                for (int i = 0; i < alphabet.Length-1; i++)
                {
                    int nbLettres = 0;
                    for (int j = 0; j < texte.Length-1; j++)
                    {
                        if (texte[j] == alphabet[i])
                        {
                            nbLettres++;
                        }
                    }
                   
                    Console.WriteLine("Il y a" + nbLettres + " " + alphabet[i]);
                    
                }

 
            }
        }
    }
}
