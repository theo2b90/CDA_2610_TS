namespace exercicesAlgo9._1
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double premiereValeur;
            double secondeValeur;

            Console.WriteLine("Donnez la première valeur");
            premiereValeur = double.Parse(Console.ReadLine());
            Console.WriteLine("Donnez la seconde valeur");
            secondeValeur = double.Parse(Console.ReadLine());

            if (premiereValeur > secondeValeur)
            {
                Console.WriteLine($"la première valeur {premiereValeur} est supérieur à la seconde valeur {secondeValeur}");
            }
            else
            {
                Console.WriteLine($"La seconde valeur {secondeValeur} est supérieur à la première valeur {premiereValeur}");
            }
        }
    }
}
