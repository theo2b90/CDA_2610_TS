namespace exercicesAlgo13._2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int i;
            int j = 0;
            string texte;
            char lettre = ' ';
            string point = ".";

            Console.WriteLine("Saisir la chaine de carractère");
            texte = Console.ReadLine();


            if (texte.Length == 1 && texte[0] == point[0])
            {
                Console.WriteLine("La chaine est vide");
            }
            else if (texte.Length == 0)
            {
                Console.WriteLine("La phrase est vide");
            }
            else
            {
                Console.WriteLine("Saisir la lettre à retrouver dans la chaine");
                lettre = Console.ReadKey().KeyChar;


                for (i = 0; i < texte.Length; i++)
                {

                    if (texte[i] == lettre)
                    {
                        j++;
                    }
                }

                if (j >= 1)
                {
                    Console.WriteLine($"La lettre {lettre} apparait {j} fois");
                }
                else 
                { 
                    Console.WriteLine("La lettre n'apparait pas"); 
                }
            }
        }
    }
}
