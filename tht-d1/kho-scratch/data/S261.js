makeLesson("S261", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "go",
        -30,
        40
      ],
      [
        "loop",
        [
          [
            "either",
            [
              "pressed"
            ],
            [
              [
                "go",
                [
                  "mx"
                ],
                40
              ]
            ],
            [
              [
                "either",
                [
                  "<",
                  [
                    "distance",
                    "Mốc vàng"
                  ],
                  25
                ],
                [
                  [
                    "say",
                    "Trong vùng"
                  ]
                ],
                [
                  [
                    "say",
                    "Ngoài vòng"
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ],
    [
      0,
      [
        "flag"
      ]
    ]
  ],
  "vars": [],
  "lists": {},
  "bugs": [
    {
      "path": [
        0,
        3,
        1,
        0,
        3,
        0,
        1
      ],
      "kind": "variable",
      "wrong": [
        "<",
        [
          "distance",
          "Mốc vàng"
        ],
        5
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": 10,
    "y": 40,
    "startX": -30,
    "wear": 1,
    "say": "Trong vùng"
  },
  "hint": "Bán kính co lại:Đổi bán kính từ 25 thành 5.",
  "positions": [
    [
      -30,
      40
    ],
    [
      20,
      90
    ],
    [
      20,
      40
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    150
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "gesture",
    "target": 0,
    "taps": 1,
    "guide": "Đèn đang ngoài vòng. Giữ đèn kéo ngang. Thả ở x 10 hoặc đúng mốc thì trong vùng. Thả ở x 50 thì ngoài vòng.",
    "call": "Viền sáng đổi khi bạn đi vào",
    "alt": 4,
    "gestures": [
      {
        "kind": "drag",
        "path": [
          [
            -30,
            40
          ],
          [
            -10,
            40
          ],
          [
            10,
            40
          ]
        ],
        "expect": {
          "x": 10,
          "y": 40,
          "startX": -30,
          "wear": 1,
          "say": "Trong vùng"
        }
      },
      {
        "kind": "drag",
        "path": [
          [
            -30,
            40
          ],
          [
            0,
            40
          ],
          [
            20,
            40
          ]
        ],
        "expect": {
          "x": 20,
          "y": 40,
          "startX": -30,
          "wear": 1,
          "say": "Trong vùng"
        }
      },
      {
        "kind": "drag",
        "path": [
          [
            -30,
            40
          ],
          [
            10,
            40
          ],
          [
            50,
            40
          ]
        ],
        "expect": {
          "x": 50,
          "y": 40,
          "startX": -30,
          "wear": 1,
          "say": "Ngoài vòng"
        }
      }
    ]
  }
});
