using System;
using System.IO;
using System.Net.Sockets;
using System.Threading;
using UnityEngine;

public class GestureClient : MonoBehaviour
{
    TcpClient client;
    Thread thread;
    StreamReader reader;

    string latestGesture = "NONE";

    void Start()
    {
        Connect();
    }

    void Connect()
    {
        try
        {
            client = new TcpClient("127.0.0.1", 6000);

            NetworkStream stream = client.GetStream();
            reader = new StreamReader(stream);

            thread = new Thread(ReceiveLoop);
            thread.IsBackground = true;
            thread.Start();

            Debug.Log("Connected to Python server");
        }
        catch (Exception e)
        {
            Debug.LogError(e.Message);
        }
    }

    void ReceiveLoop()
    {
        while (true)
        {
            try
            {
                string msg = reader.ReadLine();

                if (msg != null)
                {
                    latestGesture = msg;
                }
            }
            catch
            {
                break;
            }
        }
    }

    void Update()
    {
        Debug.Log("Gesture: " + latestGesture);

        // Example interaction
        if (latestGesture == "FIST")
        {
            transform.Rotate(Vector3.up * 100 * Time.deltaTime);
        }
    }

    void OnApplicationQuit()
    {
        thread?.Abort();
        client?.Close();
    }
}