namespace exercicesAlgo5._5
{
    internal class Program
    {
        static void Main(string[] args)
        {
            int boiteUn = 2;
            int boiteDeux = 5;
            int boiteTrois;

            boiteTrois = boiteUn;
            boiteUn = boiteDeux;
            boiteDeux = boiteTrois;

            Console.WriteLine($"Premiere boite {boiteUn}; deuxième boite {boiteDeux}");
            
        }
    }
}
