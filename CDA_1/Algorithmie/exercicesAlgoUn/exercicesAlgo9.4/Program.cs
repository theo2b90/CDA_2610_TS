namespace exercicesAlgo9._4
{
    internal class Program
    {
        static void Main(string[] args)
        {
            double nombreQuelconque;
            double nombreReel;

            Console.WriteLine("Donnez un nombre quelconque");
            nombreQuelconque = double.Parse(Console.ReadLine());

            if (nombreQuelconque >= 0)
            {
                nombreReel = nombreQuelconque;
            }
            else
            {
                nombreReel = -nombreQuelconque;
            }
            Console.WriteLine(nombreReel);

        }
    }
}
