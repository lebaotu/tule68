makeLesson("S224", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "set",
        "Khóa",
        0
      ],
      [
        "set",
        "Giây",
        6
      ],
      [
        "set",
        "Vạch",
        20
      ],
      [
        "set",
        "Vòi",
        7
      ],
      [
        "set",
        "Mực",
        0
      ],
      [
        "set",
        "Chạm",
        0
      ],
      [
        "set",
        "Lần",
        0
      ],
      [
        "say",
        "Chọn giây"
      ]
    ],
    [
      0,
      [
        "click"
      ],
      [
        "if",
        [
          "=",
          [
            "var",
            "Khóa"
          ],
          0
        ],
        [
          [
            "set",
            "Khóa",
            1
          ],
          [
            "send",
            "Rót"
          ]
        ]
      ]
    ],
    [
      0,
      [
        "receive",
        "Rót"
      ],
      [
        "repeat",
        [
          "var",
          "Giây"
        ],
        [
          [
            "if",
            [
              "=",
              [
                "var",
                "Chạm"
              ],
              0
            ],
            [
              [
                "add",
                "Mực",
                [
                  "var",
                  "Vòi"
                ]
              ],
              [
                "add",
                "Lần",
                1
              ],
              [
                "if",
                [
                  ">",
                  [
                    "var",
                    "Mực"
                  ],
                  [
                    "var",
                    "Vạch"
                  ]
                ],
                [
                  [
                    "set",
                    "Chạm",
                    [
                      "var",
                      "Lần"
                    ]
                  ]
                ]
              ]
            ]
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Chạm"
          ],
          0
        ],
        [
          [
            "send",
            "Báo"
          ]
        ],
        [
          [
            "say",
            "Chưa tới"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Báo"
      ],
      [
        "say",
        [
          "join",
          "Giây ",
          [
            "var",
            "Chạm"
          ]
        ]
      ]
    ],
    [
      2,
      [
        "flag"
      ],
      [
        "go",
        20,
        -50
      ]
    ],
    [
      3,
      [
        "flag"
      ],
      [
        "wear",
        "Một"
      ]
    ],
    [
      3,
      [
        "receive",
        "Báo"
      ],
      [
        "wear",
        "Hai"
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Giây",
    "Vạch",
    "Vòi",
    "Mực",
    "Chạm",
    "Lần"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa"
  ],
  "bugs": [
    {
      "path": [
        0,
        5
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Vòi",
        5
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Mực": 21,
    "Chạm": 3,
    "Lần": 3,
    "Vòi": 7,
    "Vạch": 20,
    "Giây": 6,
    "Khóa": 1,
    "say": "Giây 3"
  },
  "hint": "Mỗi giây chỉ 5:Đổi Vòi từ 7 thành 5.",
  "positions": [
    [
      -100,
      30
    ],
    [
      130,
      -40
    ],
    [
      20,
      -50
    ],
    [
      20,
      50
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70,
    55
  ],
  "layers": [
    4,
    3,
    1,
    2
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ếch. Mỗi giây vòi rót thêm 7. Vạch ở mức 20. Dừng đếm ở giây đầu tiên mực vượt vạch và đọc số giây đó.",
    "call": "Báo giây đầu tiên chạm vạch",
    "alt": 4
  }
});
