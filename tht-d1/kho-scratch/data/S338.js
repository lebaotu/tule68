makeLesson("S338", {
  "scripts": [
    [
      0,
      [
        "receive",
        "Đổi"
      ],
      [
        "set",
        "i",
        1
      ],
      [
        "set",
        "Phải",
        0
      ],
      [
        "set",
        "Trái",
        0
      ],
      [
        "set",
        "Bỏ",
        0
      ],
      [
        "repeat",
        [
          "length",
          "Dãy"
        ],
        [
          [
            "set",
            "Nốt",
            [
              "item",
              [
                "var",
                "i"
              ],
              "Dãy"
            ]
          ],
          [
            "add",
            "i",
            1
          ],
          [
            "either",
            [
              ">",
              [
                "var",
                "Nốt"
              ],
              60
            ],
            [
              [
                "either",
                [
                  "<",
                  [
                    "var",
                    "Nốt"
                  ],
                  90
                ],
                [
                  [
                    "add",
                    "Phải",
                    1
                  ]
                ],
                [
                  [
                    "add",
                    "Bỏ",
                    1
                  ]
                ]
              ]
            ],
            [
              [
                "add",
                "Trái",
                1
              ]
            ]
          ]
        ]
      ],
      [
        "set",
        "Vị",
        [
          "-",
          [
            "var",
            "Phải"
          ],
          [
            "var",
            "Trái"
          ]
        ]
      ],
      [
        "either",
        [
          ">",
          [
            "var",
            "Vị"
          ],
          0
        ],
        [
          [
            "either",
            [
              "<",
              [
                "var",
                "Vị"
              ],
              5
            ],
            [
              [
                "send",
                "Sáng"
              ],
              [
                "say",
                [
                  "join",
                  "Phải ",
                  [
                    "var",
                    "Vị"
                  ]
                ]
              ]
            ],
            [
              [
                "say",
                "Quá biên"
              ]
            ]
          ]
        ],
        [
          [
            "say",
            "Trái"
          ]
        ]
      ]
    ],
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
        "wipe",
        "Dãy"
      ],
      [
        "push",
        70,
        "Dãy"
      ],
      [
        "push",
        40,
        "Dãy"
      ],
      [
        "push",
        70,
        "Dãy"
      ],
      [
        "push",
        40,
        "Dãy"
      ],
      [
        "push",
        70,
        "Dãy"
      ],
      [
        "go",
        -30,
        10
      ],
      [
        "say",
        "Chạm nhịp"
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
            "Đổi"
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Sáng"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      3,
      [
        "receive",
        "Sáng"
      ],
      [
        "wear",
        "Hai"
      ]
    ],
    [
      2,
      [
        "receive",
        "Sáng"
      ],
      [
        "set",
        "Biển",
        [
          "var",
          "Vị"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "i",
    "Nốt",
    "Phải",
    "Trái",
    "Bỏ",
    "Vị",
    "Biển"
  ],
  "lists": {
    "Dãy": []
  },
  "hiddenVars": [
    "Khóa",
    "i",
    "Nốt"
  ],
  "bugs": [
    {
      "path": [
        0,
        6,
        2,
        2,
        1
      ],
      "kind": "variable",
      "wrong": [
        ">",
        [
          "var",
          "Nốt"
        ],
        80
      ]
    }
  ],
  "count": 1,
  "tests": {
    "Khóa": 1,
    "Phải": 3,
    "Trái": 2,
    "Bỏ": 0,
    "Vị": 1,
    "Biển": 1,
    "list": "70,40,70,40,70",
    "say": "Phải 1",
    "x": -30,
    "startX": -30
  },
  "hint": "Nâng ngưỡng nốt:Đổi ngưỡng nốt cao từ 60 thành 80.",
  "positions": [
    [
      -30,
      10
    ],
    [
      90,
      30
    ],
    [
      -140,
      70
    ],
    [
      10,
      -30
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    36,
    48
  ],
  "layers": [
    4,
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Ong. Nốt trên 60 và dưới 90 sang phải, nốt thấp sang trái. Ong đọc độ lệch.",
    "call": "Chuỗi hoa sáng theo đáp án nhạc",
    "alt": 4
  },
  "dense": true
});
