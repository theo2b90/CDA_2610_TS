namespace ConsoleApp2
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double rayonCercle;
            double angleA;
            double airSecteurCirculaire;

            Console.WriteLine("Donner le rayon r du cercle");
            rayonCercle = double.Parse(Console.ReadLine());
            Console.WriteLine("Donnez l'angle en degré");
            angleA = double.Parse(Console.ReadLine());

            airSecteurCirculaire = Math.PI * (rayonCercle * rayonCercle) * (angleA / 360);

            Console.WriteLine("l'air du secteur circulaire est "+ airSecteurCirculaire);
        }
    }
}
