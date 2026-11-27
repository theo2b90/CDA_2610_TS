namespace exercicesAlgo11._2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int nombreEntier;
            int diviseur = 2;
            int moduloNb;

            Console.WriteLine("Saisir le nombre pour déterminer les diviseurs");
            nombreEntier = int.Parse(Console.ReadLine());

            do
            {
                moduloNb = nombreEntier % diviseur;
                if (moduloNb == 0)
                {
                    Console.WriteLine($"diviseur de {nombreEntier} : {diviseur} ");
                };
                diviseur++;
            } while (diviseur < nombreEntier);
        }
    }
}
