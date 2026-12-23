makeLesson("S074", {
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
        "Cỡ",
        0
      ],
      [
        "set",
        "Gần",
        0
      ],
      [
        "go",
        -50,
        40
      ],
      [
        "say",
        "Đồng cỏ sẵn"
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
            "set",
            "Mốc",
            60
          ],
          [
            "set",
            "Lệch",
            40
          ],
          [
            "go",
            -50,
            [
              "+",
              [
                "var",
                "Mốc"
              ],
              [
                "var",
                "Lệch"
              ]
            ]
          ],
          [
            "set",
            "Cỡ",
            [
              "-",
              100,
              [
                "-",
                [
                  "height"
                ],
                [
                  "var",
                  "Mốc"
                ]
              ]
            ]
          ],
          [
            "size",
            [
              "var",
              "Cỡ"
            ]
          ],
          [
            "send",
            "Gần"
          ],
          [
            "either",
            [
              "<",
              [
                "var",
                "Cỡ"
              ],
              [
                "var",
                "Gần"
              ]
            ],
            [
              [
                "say",
                "Xa nhỏ hơn"
              ]
            ],
            [
              [
                "say",
                "Ngang hàng"
              ]
            ]
          ]
        ]
      ]
    ],
    [
      1,
      [
        "receive",
        "Gần"
      ],
      [
        "go",
        70,
        [
          "-",
          [
            "var",
            "Mốc"
          ],
          [
            "var",
            "Lệch"
          ]
        ]
      ],
      [
        "set",
        "Gần",
        [
          "-",
          100,
          [
            "-",
            [
              "height"
            ],
            [
              "var",
              "Mốc"
            ]
          ]
        ]
      ],
      [
        "if",
        [
          ">",
          [
            "var",
            "Gần"
          ],
          100
        ],
        [
          [
            "set",
            "Gần",
            100
          ]
        ]
      ],
      [
        "size",
        [
          "var",
          "Gần"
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
        0,
        -10
      ],
      [
        "say",
        "Chân trời"
      ]
    ],
    [
      2,
      [
        "receive",
        "Gần"
      ],
      [
        "go",
        0,
        [
          "var",
          "Mốc"
        ]
      ]
    ]
  ],
  "vars": [
    "Khóa",
    "Cỡ",
    "Gần",
    "Mốc",
    "Lệch"
  ],
  "lists": {},
  "hiddenVars": [
    "Khóa",
    "Lệch"
  ],
  "bugs": [
    {
      "path": [
        1,
        2,
        2,
        2
      ],
      "kind": "variable",
      "wrong": [
        "set",
        "Lệch",
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "y": 100,
    "startX": -50,
    "Cỡ": 60,
    "Gần": 100,
    "say": "Xa nhỏ hơn"
  },
  "hint": "Kéo về cùng hàng:Đổi độ lệch 40 thành 0.",
  "positions": [
    [
      -50,
      40
    ],
    [
      70,
      -20
    ],
    [
      0,
      -10
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    130
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "click",
    "target": 0,
    "taps": 2,
    "guide": "Bấm Chim sẻ. Đường chân trời ở mức 60. Bạn đứng cao hơn thì nhỏ hơn. Hai bạn ngang hàng thì cùng cỡ.",
    "call": "Hai bạn cùng cỡ khi ngang hàng",
    "alt": 4
  }
});
