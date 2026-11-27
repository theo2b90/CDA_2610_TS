namespace ConsoleApp1
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double rayonSphere;
            double airSphere;
            double volumeSphere;

            Console.WriteLine("Entrez la valeur du rayon");
            rayonSphere = double.Parse(Console.ReadLine());

            airSphere = 4*Math.PI*(rayonSphere*rayonSphere);
            volumeSphere = (4.0 / 3.0) * Math.PI * (rayonSphere * rayonSphere * rayonSphere);

            Console.WriteLine("l'aire de la spère est de" + airSphere + "et le volume de la sphère est de" +  volumeSphere);
        }
    }
}
