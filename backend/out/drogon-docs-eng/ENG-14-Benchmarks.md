---
title: Benchmarks
source_url: https://drogonframework.github.io/drogon-docs/#/ENG/ENG-14-Benchmarks
tech: drogon
version: eng
scraped_at: '2026-12-07T16:03:17.727338Z'
content_hash: 6a27a30ea41b81a3fb7793b7b51561076bff524cf6a3d1498f8d38c77b2f0746
breadcrumbs: []
parent: null
order: 22
license: null
---

## Benchmarks <a id="benchmarks"></a>

As a C++ Http application framework, performance should be one of the focus of attention. This section introduces Drogon's simple tests and achievements;
### Test environment <a id="test-environment"></a>

- The system is Linux CentOS 7.4;
- The device is a Dell server, the CPU is two Intel(R) Xeon(R) CPUs E5-2670 @ 2.60GHz, 16 cores and 32 threads;
- Memory 64GB;
- gcc version 7.3.0;

### Test plan and results <a id="test-plan-and-results"></a>

We just want to test the performance of the drogon framework, so we want to simplify the controller's processing as much as possible. We only do an HttpSimpleController and register it on the `/benchmark` path. The controller returns `` <p>Hello, world!</p> `` for any request. Set the number of drogon threads to 16. The processing function is as follows and you can find the source code at the `drogon/examples/benchmark` path:
```text
void BenchmarkCtrl::asyncHandleHttpRequest(const HttpRequestPtr &req, std::function<void (const HttpResponsePtr &)> &&callback)
{
    //write your application logic here
    auto resp = HttpResponse::newHttpResponse();
    resp->setBody("<p>Hello, world!</p>");
    resp->setExpiredTime(0);
    callback(resp);
}
```

For comparison, I chose nginx for comparison testing, wrote a `hello_world_module`, and compiled it with the nginx source. The nginx worker\_processes parameter is set to 16.
The test tool is `httpress`, a good performance HTTP stress test tool.
We adjust the parameters of httpress, test each set of parameters five times, and record the maximum and minimum values ​of the number of requests processed per second. The test results are as follows:
```mermaid
block-beta
columns 4
  h_0["<b>Command line</b>"]
  h_1["<b>Description</b>"]
  h_2["<b>Drogon(kQPS)</b>"]
  h_3["<b>nginx(kQPS)</b>"]
  c_0_0["httpress -c 100 -n 1000000 -t 16 -k -q URL"]
  c_0_1["100 connections, 1 million requests, 16 threads,Keep-Alive"]
  c_0_2["561/552"]
  c_0_3["330/329"]
  c_1_0["httpress -c 100 -n 1000000 -t 12 -q URL"]
  c_1_1["100 connections, 1 million requests, 12 threads, no Keep-Alive"]
  c_1_2["140/135"]
  c_1_3["31/49"]
  c_2_0["httpress -c 1000 -n 1000000 -t 16 -k -q URL"]
  c_2_1["1000 connections, 1 million requests, 16 threads,Keep-Alive"]
  c_2_2["573/565"]
  c_2_3["333/327"]
  c_3_0["httpress -c 1000 -n 1000000 -t 16 -q URL"]
  c_3_1["1000 connections, 1 million requests, 16 threads,no Keep-Alive"]
  c_3_2["155/143"]
  c_3_3["52/50"]
  c_4_0["httpress -c 10000 -n 4000000 -t 16 -k -q URL"]
  c_4_1["10000 connections, 4 million requests, 16 threads,Keep-Alive"]
  c_4_2["512/508"]
  c_4_3["316/314"]
  c_5_0["httpress -c 10000 -n 1000000 -t 16 -q URL"]
  c_5_1["10000 connections, 1 million requests, 16 threads,no Keep-Alive"]
  c_5_2["143/141"]
  c_5_3["43/40"]
```

| Command line | Description | Drogon(kQPS) | nginx(kQPS) |
|:---|:---|:---:|:---:|
| httpress -c 100 -n 1000000 -t 16 -k -q URL | 100 connections, 1 million requests, 16 threads,Keep-Alive | 561/552 | 330/329 |
| httpress -c 100 -n 1000000 -t 12 -q URL | 100 connections, 1 million requests, 12 threads, no Keep-Alive | 140/135 | 31/49 |
| httpress -c 1000 -n 1000000 -t 16 -k -q URL | 1000 connections, 1 million requests, 16 threads,Keep-Alive | 573/565 | 333/327 |
| httpress -c 1000 -n 1000000 -t 16 -q URL | 1000 connections, 1 million requests, 16 threads,no Keep-Alive | 155/143 | 52/50 |
| httpress -c 10000 -n 4000000 -t 16 -k -q URL | 10000 connections, 4 million requests, 16 threads,Keep-Alive | 512/508 | 316/314 |
| httpress -c 10000 -n 1000000 -t 16 -q URL | 10000 connections, 1 million requests, 16 threads,no Keep-Alive | 143/141 | 43/40 |

As you can see, using the Keep-Alive option on the client side, drogon can process more than 500,000 requests per second in the case where a connection can send multiple requests. This score is quite good. In the case that each request initiates a connection, CPU time will be spent on TCP connection establishment and disconnection, and the throughput will drop to 140,000 requests per second, which is reasonable.
It's easy to see that drogon has a clear advantage over nginx in the above test. If someone does a more accurate test, please correct me.
The image below is a screenshot of a test:
![Test Result](https://drogonframework.github.io/drogon-docs/images/benchmark.png)
# Next: [Causal profiling with coz](#/ENG/ENG-15-Coz) <a id="next-causal-profiling-with-coz"></a>
