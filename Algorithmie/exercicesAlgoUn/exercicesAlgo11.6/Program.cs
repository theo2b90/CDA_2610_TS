namespace exercicesAlgo11._6
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double joueurUnScore = 0;
            double joueurDeuxScore = 0;
            double joueurUnNumero = 0;
            double joueurDeuxNumero = 0;
            Random rnd = new Random();

            do
            {
                joueurDeuxNumero = rnd.Next(0, 3);
                Console.WriteLine("Saisir un chiffre entre 0 et 2 en écriture décimale");
                joueurUnNumero = double.Parse(Console.ReadLine());
                if (joueurUnNumero == joueurDeuxNumero)
                {
                    Console.WriteLine($"{joueurUnNumero}, {joueurDeuxNumero}");
                    Console.WriteLine($"{joueurUnScore}, {joueurDeuxScore}");
                }
                else if (joueurUnNumero == joueurDeuxNumero + 1)
                {
                    joueurDeuxScore++;
                    Console.WriteLine($"{joueurUnNumero}, {joueurDeuxNumero}");
                    Console.WriteLine($"{joueurUnScore}, {joueurDeuxScore}");
                }
                else if (joueurUnNumero == joueurDeuxNumero - 1)
                {
                    joueurUnScore++;
                    Console.WriteLine($"{joueurUnNumero}, {joueurDeuxNumero}");
                    Console.WriteLine($"{joueurUnScore}, {joueurDeuxScore}");
                }
                else if (joueurUnNumero == joueurDeuxNumero + 2)
                {
                    joueurUnScore += 2;
                    Console.WriteLine($"{joueurUnNumero}, {joueurDeuxNumero}");
                    Console.WriteLine($"{joueurUnScore}, {joueurDeuxScore}");
                }
                else if (joueurDeuxNumero == joueurUnNumero + 2)
                {
                    joueurDeuxScore += 2;
                    Console.WriteLine($"{joueurUnNumero}, {joueurDeuxNumero}");
                    Console.WriteLine($"{joueurUnScore}, {joueurDeuxScore}");
                };
            } while (joueurUnScore < 10 || joueurDeuxScore < 10 || joueurUnNumero < 0);

        }
    }
}
