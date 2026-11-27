using System.ComponentModel.Design;

namespace exercicesAlgo9._2
{
    internal class Program
    {
        static void Main(string[] args)
        {

            double premiereValeur;
            double secondeValeur;
            double troisiemeValeur;

            Console.WriteLine("Donnez la première valeur");
            premiereValeur = double.Parse(Console.ReadLine());
            Console.WriteLine("Donnez la seconde valeur");
            secondeValeur = double.Parse(Console.ReadLine());
            Console.WriteLine("Donnez la troisième valeur");
            troisiemeValeur = double.Parse(Console.ReadLine());

            if (secondeValeur > troisiemeValeur && secondeValeur < premiereValeur || secondeValeur < troisiemeValeur && secondeValeur > premiereValeur)
            {
                if (premiereValeur < troisiemeValeur)
                {
                    Console.WriteLine($"{premiereValeur}, {secondeValeur}, {troisiemeValeur}");
                }
                else
                {
                    Console.WriteLine($"{troisiemeValeur}, {secondeValeur}, {premiereValeur}");
                }
            }
            else if (premiereValeur > troisiemeValeur && premiereValeur < secondeValeur || premiereValeur > secondeValeur && premiereValeur < troisiemeValeur)
            {
                if (troisiemeValeur < secondeValeur)
                {
                    Console.WriteLine($"{troisiemeValeur}, {premiereValeur}, {secondeValeur}");
                }
                else
                {
                    Console.WriteLine($"{secondeValeur}, {premiereValeur}, {troisiemeValeur}");
                }

            }
            else if (troisiemeValeur > secondeValeur && troisiemeValeur < premiereValeur || troisiemeValeur < secondeValeur && troisiemeValeur > premiereValeur)
            {
                if (premiereValeur > secondeValeur)
                {
                    Console.WriteLine($"{secondeValeur}, {troisiemeValeur}, {premiereValeur}");
                }
                else
                {
                    Console.WriteLine($"{premiereValeur}, {troisiemeValeur}, {secondeValeur}");
                }
            }

        }
    }
}
