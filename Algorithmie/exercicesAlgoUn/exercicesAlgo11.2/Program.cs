namespace exercicesAlgo11._2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double nombreEntier;
            double diviseur = 2;
            double moduloNb;

            Console.WriteLine("Saisir le nombre pour déterminer les diviseurs");
            nombreEntier = double.Parse(Console.ReadLine());

            do
            {
                moduloNb = nombreEntier % diviseur;
                if (moduloNb == 0)
                {
                    Console.WriteLine(diviseur);
                }
                diviseur++;
            } while (diviseur < nombreEntier);
        }
    }
}
