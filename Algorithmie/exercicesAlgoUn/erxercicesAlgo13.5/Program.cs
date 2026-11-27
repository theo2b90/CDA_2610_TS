namespace erxercicesAlgo13._5
{
    internal class Program
    {
        static void Main(string[] args)
        {
            string palindrome = " ";
            string phraseNiPointNiEspace;
            string gaucheDroite = "";
            string droiteGauche ="";

            Console.WriteLine("Saisir le palindrome");
            palindrome = Console.ReadLine();

            if (palindrome.Length == 0)
            {
                Console.WriteLine("Phrase vide");
            }
            else if (palindrome.Length == 1 && palindrome == ".")
            {
                Console.WriteLine("Chaine vide");
            }else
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
                    if (palindrome[i] != ' ' && palindrome[i] != '.')
                    {
                        droiteGauche += palindrome[i];
                    }
                }
            }

            if(gaucheDroite == droiteGauche)
            {
                Console.WriteLine("C'est un palindrome");
            }
        }
    }
}
