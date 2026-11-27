namespace exercicesAlgo11._5
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double sommeDepot;
            double totalMagasins = 0;

            Console.WriteLine("Veuillez entrer une somme à déposer");
            sommeDepot = double.Parse(Console.ReadLine());
            do {
                sommeDepot = sommeDepot - (sommeDepot / 2 + 1);
                if (sommeDepot > 0)
                {
                    totalMagasins++;
                }

            }while (sommeDepot > sommeDepot/2+1);

            if (sommeDepot > 0)
            {
                totalMagasins++;
            }

            Console.WriteLine(totalMagasins);
        }
    }
}
